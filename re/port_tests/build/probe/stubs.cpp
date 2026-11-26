#include <stdio.h>
#include <stdlib.h>
#include <stdarg.h>
void error(const char *s, ...) { va_list a; va_start(a,s); vfprintf(stderr,s,a); va_end(a); fputc('\n',stderr); abort(); }
void warning(const char *s, ...) {}
void debug(const char *s, ...) {}
void debug(int l, const char *s, ...) {}
