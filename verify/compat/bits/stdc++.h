// <bits/stdc++.h> is a libstdc++ convenience header with no libc++ equivalent,
// so release sources that include it do not build under Apple clang.
//
// This shim exists so the UNMODIFIED release sources compile.  We never patch a
// release: put this directory on CPLUS_INCLUDE_PATH instead.
//
//     CPLUS_INCLUDE_PATH=verify/compat cc -O3 -std=c++20 ...
//
// src/verify_release_archives.py does this automatically.
#pragma once
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <deque>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <queue>
#include <set>
#include <sstream>
#include <string>
#include <tuple>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>
