// Tiny case runner shared by every H1 routine ("kind"). Nothing here is part of the engine.
#ifndef PORT_HARNESS_H
#define PORT_HARNESS_H

#include <map>
#include <string>
#include <vector>
#include <stdint.h>

// One line of a case file: key=value pairs.
struct Case {
	std::map<std::string, std::string> kv;
	bool has(const std::string &k) const { return kv.count(k) != 0; }
	std::string str(const std::string &k) const;          // fatal if missing
	long long num(const std::string &k) const;            // decimal, fatal if missing
	long long num(const std::string &k, long long def) const;
};

// What a kind fills in; printed as one result line.
struct Result {
	std::vector<std::pair<std::string, std::string> > kv;
	void set(const std::string &k, const std::string &v) { kv.push_back(std::make_pair(k, v)); }
	void setNum(const std::string &k, long long v);
};

typedef void (*KindFn)(const Case &c, Result &r);
void registerKind(const char *name, KindFn fn);

// helpers for kinds
std::vector<uint8_t> &fileBytes(const std::string &path);   // cached whole-file read, fatal if missing
uint64_t fnv1a64(const uint8_t *p, size_t n);
std::string hex64(uint64_t v);

#endif
