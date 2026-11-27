// port_runner <cases-file> <results-file>
// Reads one case per line (key=value tokens separated by tabs), runs the routine named by kind=... in a child
// process (so a crash or a hang in a deliberately wrong variant is a result, not the end of the run), and writes one
// result line per case: id=... status=ok|error|crash|timeout followed by the kind's own fields.
#include "harness.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <fstream>
#include <sstream>
#include <stdexcept>
#include <unistd.h>
#include <signal.h>
#include <sys/wait.h>

void installErrorHandler();

static std::map<std::string, KindFn> &kinds() {
	static std::map<std::string, KindFn> m;
	return m;
}
void registerKind(const char *name, KindFn fn) { kinds()[name] = fn; }

std::string Case::str(const std::string &k) const {
	std::map<std::string, std::string>::const_iterator i = kv.find(k);
	if (i == kv.end()) throw std::runtime_error("case has no field " + k);
	return i->second;
}
long long Case::num(const std::string &k) const { return strtoll(str(k).c_str(), 0, 10); }
long long Case::num(const std::string &k, long long def) const { return has(k) ? num(k) : def; }
void Result::setNum(const std::string &k, long long v) {
	char b[32];
	snprintf(b, sizeof(b), "%lld", v);
	set(k, b);
}

std::vector<uint8_t> &fileBytes(const std::string &path) {
	static std::map<std::string, std::vector<uint8_t> > cache;
	std::map<std::string, std::vector<uint8_t> >::iterator i = cache.find(path);
	if (i != cache.end()) return i->second;
	FILE *f = fopen(path.c_str(), "rb");
	if (!f) throw std::runtime_error("cannot open " + path);
	std::vector<uint8_t> v;
	uint8_t buf[65536];
	size_t n;
	while ((n = fread(buf, 1, sizeof(buf), f)) > 0) v.insert(v.end(), buf, buf + n);
	fclose(f);
	return cache[path] = v;
}
uint64_t fnv1a64(const uint8_t *p, size_t n) {
	uint64_t h = 1469598103934665603ULL;
	for (size_t i = 0; i < n; i++) { h ^= p[i]; h *= 1099511628211ULL; }
	return h;
}
std::string hex64(uint64_t v) {
	char b[20];
	snprintf(b, sizeof(b), "%016llx", (unsigned long long)v);
	return b;
}

static std::string line(const std::string &id, const std::string &status, const Result &r) {
	std::string s = "id=" + id + "\tstatus=" + status;
	for (size_t i = 0; i < r.kv.size(); i++) s += "\t" + r.kv[i].first + "=" + r.kv[i].second;
	return s;
}

static std::string runOne(const Case &c) {
	std::string id = c.has("id") ? c.str("id") : "?";
	if (getenv("PORT_NOFORK")) {                  // debugging: run the case in this process (a crash then crashes the runner, which a debugger can catch)
		std::string status = "ok";
		Result r;
		try {
			std::map<std::string, KindFn>::iterator k = kinds().find(c.str("kind"));
			if (k == kinds().end()) throw std::runtime_error("unknown kind " + c.str("kind"));
			k->second(c, r);
		} catch (std::exception &e) {
			status = "error";
			r.set("msg", std::string(e.what()).substr(0, 120));
		}
		return line(id, status, r);
	}
	int fd[2];
	if (pipe(fd) != 0) { perror("pipe"); exit(2); }
	fflush(stdout);
	pid_t pid = fork();
	if (pid == 0) {
		close(fd[0]);
		alarm(60);
		std::string out;
		Result r;
		std::string status = "ok";
		try {
			std::map<std::string, KindFn>::iterator k = kinds().find(c.str("kind"));
			if (k == kinds().end()) throw std::runtime_error("unknown kind " + c.str("kind"));
			k->second(c, r);
			for (size_t i = 0; i < r.kv.size(); i++)
				if (r.kv[i].first == "status") { status = r.kv[i].second; r.kv.erase(r.kv.begin() + i); break; }
		} catch (std::exception &e) {
			status = "error";
			r.set("msg", std::string(e.what()).substr(0, 120));
			for (size_t i = 0; i < r.kv.size(); i++) if (r.kv[i].first == "status") { r.kv.erase(r.kv.begin() + i); break; }
		}
		out = line(id, status, r);
		size_t off = 0;
		while (off < out.size()) { ssize_t n = write(fd[1], out.data() + off, out.size() - off); if (n <= 0) break; off += n; }
		_exit(0);
	}
	close(fd[1]);
	std::string got;
	char buf[4096];
	ssize_t n;
	while ((n = read(fd[0], buf, sizeof(buf))) > 0) got.append(buf, n);
	close(fd[0]);
	int st = 0;
	waitpid(pid, &st, 0);
	if (!got.empty()) return got;
	Result r;
	if (WIFSIGNALED(st)) {
		int sig = WTERMSIG(st);
		r.setNum("signal", sig);
		return line(id, sig == SIGALRM ? "timeout" : "crash", r);
	}
	return line(id, "crash", r);
}

int main(int argc, char **argv) {
	installErrorHandler();
	if (argc != 3) { fprintf(stderr, "usage: %s cases.txt results.txt\n", argv[0]); return 2; }
	std::ifstream in(argv[1]);
	if (!in) { fprintf(stderr, "cannot read %s\n", argv[1]); return 2; }
	FILE *out = fopen(argv[2], "w");
	if (!out) { fprintf(stderr, "cannot write %s\n", argv[2]); return 2; }
	std::string l;
	long n = 0;
	while (std::getline(in, l)) {
		if (l.empty() || l[0] == '#') continue;
		Case c;
		std::stringstream ss(l);
		std::string tok;
		while (std::getline(ss, tok, '\t')) {
			size_t eq = tok.find('=');
			if (eq != std::string::npos) c.kv[tok.substr(0, eq)] = tok.substr(eq + 1);
		}
		fprintf(out, "%s\n", runOne(c).c_str());
		fflush(out);   // a forked child that exits through exit() must not flush a copy of a half-written buffer
		n++;
	}
	fclose(out);
	fprintf(stderr, "ran %ld cases\n", n);
	return 0;
}
