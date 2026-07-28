#include "portable_std.hpp"
using namespace std;

// Independent range emitter for the frozen rich_s3_10_hkkh state database.
//
// The frozen rows are pre-completion selected-incidence states: both anomaly
// colours are represented by their two starts, including the deficiency-zero
// colour.  In particular, the producer must not insert a completed full-K
// mask while joining the five clean regions.  The later incidence-forest
// checker is what completes K and proves that no state extends.

struct Mask {
  uint64_t c0 = 0, c1 = 0, l0 = 0, l1 = 0, l2 = 0;
};

static inline bool disjoint(const Mask &a, const Mask &b) {
  return !((a.c0 & b.c0) | (a.c1 & b.c1) | (a.l0 & b.l0) |
           (a.l1 & b.l1) | (a.l2 & b.l2));
}

static inline Mask unite(Mask a, const Mask &b) {
  a.c0 |= b.c0;
  a.c1 |= b.c1;
  a.l0 |= b.l0;
  a.l1 |= b.l1;
  a.l2 |= b.l2;
  return a;
}

struct Record {
  uint16_t start = 65535, exit = 65535;
  Mask mask{};
  uint8_t omission_count = 0;
  array<uint16_t, 7> omissions{};
};

struct Category {
  vector<Record> records;
  array<vector<int>, 720> by_start, by_exit;
};

struct Region {
  int category = -1;
  bool empty = true;
};

struct Case {
  int dh = 0, dk = 0;
  string pattern;
  array<Region, 5> regions;
};

struct Option {
  int record_index;
  uint16_t anomaly_start;
};

struct State {
  Mask clean{};
  array<uint16_t, 2> h{65535, 65535}, k{65535, 65535};
  uint8_t h_count = 0, k_count = 0;
  array<uint16_t, 7> omissions{
      65535, 65535, 65535, 65535, 65535, 65535, 65535};
  uint8_t omission_count = 0;
};

#pragma pack(push, 1)
struct Output {
  uint64_t c0, c1, l0, l1, l2;
  uint16_t omissions[7], h0, h1, k0, k1;
  uint8_t omission_count, dh, dk;
};
#pragma pack(pop)
static_assert(sizeof(Output) == 65);

struct OutputHash {
  size_t operator()(const Output &out) const noexcept {
    const size_t word_count = sizeof(Output) / sizeof(uint64_t);
    const auto *bytes = reinterpret_cast<const uint8_t *>(&out);
    uint64_t hash = 0x9e3779b97f4a7c15ULL;
    for (size_t i = 0; i < word_count; ++i) {
      // Output is intentionally packed to the frozen 65-byte wire format.
      // Copying avoids an unaligned uint64_t load from an alignment-one object.
      uint64_t word;
      memcpy(&word, bytes + i * sizeof(word), sizeof(word));
      hash ^= word + 0x9e3779b97f4a7c15ULL + (hash << 6) + (hash >> 2);
    }
    for (size_t i = word_count * 8; i < sizeof(Output); ++i) {
      hash ^= static_cast<uint64_t>(bytes[i]) + (hash << 6) + (hash >> 2);
    }
    return static_cast<size_t>(hash);
  }
};

struct OutputEqual {
  bool operator()(const Output &a, const Output &b) const noexcept {
    return memcmp(&a, &b, sizeof(Output)) == 0;
  }
};

vector<array<int, 6>> permutations6;
unordered_map<string, int> permutation_id;
static uint8_t weight_table[720][720];
array<array<uint16_t, 6>, 720> successors;
vector<Category> categories;
vector<Case> cases;
array<uint16_t, 720> permutation_loop, permutation_class;
array<array<uint64_t, 2>, 144> loop_classes;
unordered_set<Output, OutputHash, OutputEqual> outputs;
vector<array<vector<Option>, 2>> category_options;

uint64_t stat_cases = 0, stat_processed = 0, stat_skipped_empty = 0;
uint64_t stat_nodes = 0, stat_leaves = 0;

int id(const array<int, 6> &permutation) {
  string key;
  for (int value : permutation) key.push_back(static_cast<char>('0' + value));
  return permutation_id.at(key);
}

void initialize_permutations() {
  array<int, 6> permutation = {1, 2, 3, 4, 5, 6};
  do {
    int index = static_cast<int>(permutations6.size());
    permutations6.push_back(permutation);
    string key;
    for (int value : permutation)
      key.push_back(static_cast<char>('0' + value));
    permutation_id[key] = index;
  } while (next_permutation(permutation.begin(), permutation.end()));

  for (int left = 0; left < 720; ++left) {
    int successor_count = 0;
    for (int right = 0; right < 720; ++right) {
      int weight = 6;
      for (int overlap = 5; overlap >= 1; --overlap) {
        bool matches = true;
        for (int offset = 0; offset < overlap; ++offset) {
          if (permutations6[left][6 - overlap + offset] !=
              permutations6[right][offset]) {
            matches = false;
            break;
          }
        }
        if (matches) {
          weight = 6 - overlap;
          break;
        }
      }
      weight_table[left][right] = static_cast<uint8_t>(weight);
      if (weight == 3)
        successors[left][successor_count++] = static_cast<uint16_t>(right);
    }
    if (successor_count != 6) throw runtime_error("successor count");
  }
}

void load_inputs(const string &record_path, const string &case_path,
                 const string &loop_path) {
  ifstream records(record_path, ios::binary);
  uint32_t category_count = 0;
  records.read(reinterpret_cast<char *>(&category_count), 4);
  categories.resize(category_count);
  for (uint32_t category_index = 0; category_index < category_count;
       ++category_index) {
    int b, length, mode;
    uint32_t count;
    records.read(reinterpret_cast<char *>(&b), 4);
    records.read(reinterpret_cast<char *>(&length), 4);
    records.read(reinterpret_cast<char *>(&mode), 4);
    records.read(reinterpret_cast<char *>(&count), 4);
    auto &category = categories[category_index];
    category.records.resize(count);
    for (uint32_t record_index = 0; record_index < count; ++record_index) {
      auto &record = category.records[record_index];
      records.read(reinterpret_cast<char *>(&record.start), 2);
      records.read(reinterpret_cast<char *>(&record.exit), 2);
      records.read(reinterpret_cast<char *>(&record.mask.c0), 8);
      records.read(reinterpret_cast<char *>(&record.mask.c1), 8);
      records.read(reinterpret_cast<char *>(&record.mask.l0), 8);
      records.read(reinterpret_cast<char *>(&record.mask.l1), 8);
      records.read(reinterpret_cast<char *>(&record.mask.l2), 8);
      records.read(reinterpret_cast<char *>(&record.omission_count), 1);
      for (int index = 0; index < 7; ++index)
        records.read(reinterpret_cast<char *>(&record.omissions[index]), 2);
      if (!records || record.start >= 720 || record.exit >= 720 ||
          record.omission_count > 7)
        throw runtime_error("record field range");
      for (int index = 0; index < record.omission_count; ++index)
        if (record.omissions[index] >= 720)
          throw runtime_error("omission range");
      category.by_start[record.start].push_back(record_index);
      category.by_exit[record.exit].push_back(record_index);
    }
  }
  if (!records || records.peek() != EOF) throw runtime_error("record parse");

  ifstream table(case_path);
  int declared_categories, case_count;
  table >> declared_categories >> case_count;
  if (declared_categories != static_cast<int>(category_count))
    throw runtime_error("case/category mismatch");
  string tag;
  for (int index = 0; index < declared_categories; ++index) {
    int category_index, b, length;
    char mode;
    table >> tag >> category_index >> b >> length >> mode;
    if (tag != "CAT" || category_index != index)
      throw runtime_error("category table parse");
  }
  for (int index = 0; index < case_count; ++index) {
    Case current;
    table >> tag >> current.dh >> current.dk >> current.pattern;
    if (tag != "CASE") throw runtime_error("case parse");
    for (int region_index = 0; region_index < 5; ++region_index) {
      int count;
      table >> count;
      vector<int> ids(count);
      for (int &category_id : ids) table >> category_id;
      int left_weight, right_weight, direct_weight;
      table >> left_weight >> right_weight >> direct_weight;
      if (count) {
        if (count != 1 || ids[0] < 0 ||
            ids[0] >= static_cast<int>(category_count))
          throw runtime_error("region category");
        current.regions[region_index].category = ids[0];
        current.regions[region_index].empty = false;
      }
    }
    cases.push_back(current);
  }
  if (!table) throw runtime_error("case table short");

  ifstream loops(loop_path, ios::binary);
  for (int index = 0; index < 720; ++index) {
    loops.read(reinterpret_cast<char *>(&permutation_loop[index]), 2);
    loops.read(reinterpret_cast<char *>(&permutation_class[index]), 2);
    if (!loops || permutation_loop[index] >= 144 ||
        permutation_class[index] >= 120)
      throw runtime_error("loop-data range");
  }
  for (auto &mask : loop_classes) {
    loops.read(reinterpret_cast<char *>(&mask[0]), 8);
    loops.read(reinterpret_cast<char *>(&mask[1]), 8);
  }
  if (!loops || loops.peek() != EOF) throw runtime_error("loop parse");
}

bool has_class(const Mask &mask, int cls) {
  return cls < 64 ? ((mask.c0 >> cls) & 1)
                  : ((mask.c1 >> (cls - 64)) & 1);
}

bool has_loop(const Mask &mask, int loop) {
  if (loop < 64) return (mask.l0 >> loop) & 1;
  if (loop < 128) return (mask.l1 >> (loop - 64)) & 1;
  return (mask.l2 >> (loop - 128)) & 1;
}

bool valid(const State &state, int dh, int dk) {
  vector<int> h_loops, k_loops;
  for (int index = 0; index < state.h_count; ++index) {
    int start = state.h[index];
    int loop = permutation_loop[start], cls = permutation_class[start];
    if (has_loop(state.clean, loop) || has_class(state.clean, cls))
      return false;
    if (find(h_loops.begin(), h_loops.end(), loop) == h_loops.end())
      h_loops.push_back(loop);
  }
  for (int index = 0; index < state.k_count; ++index) {
    int start = state.k[index];
    int loop = permutation_loop[start], cls = permutation_class[start];
    if (has_loop(state.clean, loop) || has_class(state.clean, cls))
      return false;
    if (find(k_loops.begin(), k_loops.end(), loop) == k_loops.end())
      k_loops.push_back(loop);
  }
  for (int loop : h_loops)
    if (find(k_loops.begin(), k_loops.end(), loop) != k_loops.end())
      return false;
  for (int hi = 0; hi < state.h_count; ++hi)
    for (int ki = 0; ki < state.k_count; ++ki)
      if (permutation_class[state.h[hi]] == permutation_class[state.k[ki]])
        return false;

  uint64_t h0 = 0, h1 = 0, k0 = 0, k1 = 0;
  for (int index = 0; index < state.h_count; ++index) {
    int cls = permutation_class[state.h[index]];
    if (cls < 64)
      h0 |= 1ULL << cls;
    else
      h1 |= 1ULL << (cls - 64);
  }
  for (int index = 0; index < state.k_count; ++index) {
    int cls = permutation_class[state.k[index]];
    if (cls < 64)
      k0 |= 1ULL << cls;
    else
      k1 |= 1ULL << (cls - 64);
  }
  auto omega = [&](const vector<int> &loops, uint64_t c0, uint64_t c1) {
    int value = 0;
    for (int loop : loops) {
      value += __builtin_popcountll(loop_classes[loop][0] & c0);
      value += __builtin_popcountll(loop_classes[loop][1] & c1);
    }
    return value;
  };
  return omega(h_loops, state.clean.c0 | k0, state.clean.c1 | k1) <= dh &&
         omega(k_loops, state.clean.c0 | h0, state.clean.c1 | h1) <= dk;
}

vector<int> preceding_records(const Region &region, int target) {
  vector<int> output;
  if (region.empty) return output;
  const auto &category = categories[region.category];
  for (int exit = 0; exit < 720; ++exit)
    if (weight_table[exit][target] == 3)
      output.insert(output.end(), category.by_exit[exit].begin(),
                    category.by_exit[exit].end());
  return output;
}

vector<Option> options_for(int category_id, int dh, int dk, char colour) {
  vector<Option> result;
  const auto &category = categories[category_id];
  for (int record_index = 0;
       record_index < static_cast<int>(category.records.size());
       ++record_index) {
    const auto &record = category.records[record_index];
    for (int start : successors[record.exit]) {
      State state;
      state.clean = record.mask;
      state.omission_count = record.omission_count;
      copy_n(record.omissions.begin(), record.omission_count,
             state.omissions.begin());
      if (colour == 'H') {
        state.h[0] = start;
        state.h_count = 1;
      } else {
        state.k[0] = start;
        state.k_count = 1;
      }
      if (valid(state, dh, dk))
        result.push_back({record_index, static_cast<uint16_t>(start)});
    }
  }
  return result;
}

bool append_record(State &state, const Record &record) {
  if (!disjoint(state.clean, record.mask) ||
      state.omission_count + record.omission_count > 6)
    return false;
  state.clean = unite(state.clean, record.mask);
  copy_n(record.omissions.begin(), record.omission_count,
         state.omissions.begin() + state.omission_count);
  state.omission_count += record.omission_count;
  return true;
}

void emit(const State &state, int dh, int dk) {
  if (state.omission_count != 6 || state.h_count != 2 ||
      state.k_count != 2)
    return;
  auto omissions = state.omissions;
  sort(omissions.begin(), omissions.begin() + state.omission_count);
  Output output{};
  output.c0 = state.clean.c0;
  output.c1 = state.clean.c1;
  output.l0 = state.clean.l0;
  output.l1 = state.clean.l1;
  output.l2 = state.clean.l2;
  for (int index = 0; index < 7; ++index)
    output.omissions[index] = omissions[index];
  output.h0 = state.h[0];
  output.h1 = state.h[1];
  output.k0 = state.k[0];
  output.k1 = state.k[1];
  output.omission_count = state.omission_count;
  output.dh = static_cast<uint8_t>(dh);
  output.dk = static_cast<uint8_t>(dk);
  outputs.insert(output);
}

bool search_case(const Case &current) {
  // The shipped "rich" producer handles five nonempty clean regions.  Empty
  // region cases were separate trivial/per-case branches in the frozen merge.
  for (const Region &region : current.regions)
    if (region.empty) return false;

  const int canonical_start = id({1, 2, 3, 4, 5, 6});
  const auto region0 =
      preceding_records(current.regions[0], canonical_start);
  vector<int> region4(categories[current.regions[4].category].records.size());
  iota(region4.begin(), region4.end(), 0);
  const array<char, 3> next_colour = {'K', 'K', 'H'};  // HKKH
  array<const vector<Option> *, 3> middle = {
      &category_options[current.regions[1].category][1],
      &category_options[current.regions[2].category][1],
      &category_options[current.regions[3].category][0],
  };

  struct Task {
    int kind;  // 0 plain record, 1 record plus following anomaly start
    int region;
    size_t size;
  };
  vector<Task> tasks = {
      {0, 0, region0.size()}, {0, 4, region4.size()},
      {1, 1, middle[0]->size()}, {1, 2, middle[1]->size()},
      {1, 3, middle[2]->size()},
  };
  sort(tasks.begin(), tasks.end(),
       [](const Task &left, const Task &right) {
         return left.size < right.size;
       });

  State initial;
  initial.h[0] = canonical_start;
  initial.h_count = 1;
  if (!valid(initial, current.dh, current.dk)) return true;

  function<void(int, State)> dfs = [&](int depth, State state) {
    ++stat_nodes;
    if (depth == 5) {
      ++stat_leaves;
      emit(state, current.dh, current.dk);
      return;
    }
    const Task task = tasks[depth];
    if (task.kind == 0) {
      const vector<int> &indices = task.region == 0 ? region0 : region4;
      const auto &category =
          categories[current.regions[task.region].category];
      for (int record_index : indices) {
        State next = state;
        if (!append_record(next, category.records[record_index])) continue;
        if (valid(next, current.dh, current.dk)) dfs(depth + 1, next);
      }
    } else {
      int middle_index = task.region - 1;
      const auto &category =
          categories[current.regions[task.region].category];
      for (const Option &option : *middle[middle_index]) {
        State next = state;
        if (!append_record(next, category.records[option.record_index]))
          continue;
        if (next_colour[middle_index] == 'H')
          next.h[next.h_count++] = option.anomaly_start;
        else
          next.k[next.k_count++] = option.anomaly_start;
        if (valid(next, current.dh, current.dk)) dfs(depth + 1, next);
      }
    }
  };
  dfs(0, initial);
  return true;
}

int main(int argc, char **argv) {
  if (argc != 7) {
    cerr << "usage: records cases loop begin end output\n";
    return 2;
  }
  const string record_path = argv[1], case_path = argv[2], loop_path = argv[3];
  int begin = stoi(argv[4]), end = stoi(argv[5]);
  const string output_path = argv[6];

  initialize_permutations();
  load_inputs(record_path, case_path, loop_path);
  category_options.resize(categories.size());
  for (int category = 0; category < static_cast<int>(categories.size());
       ++category) {
    category_options[category][0] = options_for(category, 1, 0, 'H');
    category_options[category][1] = options_for(category, 1, 0, 'K');
  }

  vector<const Case *> selected;
  for (const Case &current : cases)
    if (current.dh == 1 && current.dk == 0 && current.pattern == "HKKH")
      selected.push_back(&current);
  if (selected.size() != 9880) {
    cerr << "selected case mismatch: " << selected.size() << "\n";
    return 3;
  }
  if (begin < 0 || end < begin || end > static_cast<int>(selected.size())) {
    cerr << "bad range\n";
    return 4;
  }

  auto started = chrono::steady_clock::now();
  for (int index = begin; index < end; ++index) {
    ++stat_cases;
    if (search_case(*selected[index]))
      ++stat_processed;
    else
      ++stat_skipped_empty;
    cerr << "case " << index << " unique " << outputs.size() << " sec "
         << chrono::duration<double>(chrono::steady_clock::now() - started)
                .count()
         << "\n";
  }

  vector<Output> rows(outputs.begin(), outputs.end());
  sort(rows.begin(), rows.end(), [](const Output &left, const Output &right) {
    return memcmp(&left, &right, sizeof(Output)) < 0;
  });
  ofstream output(output_path, ios::binary);
  uint64_t row_count = rows.size();
  output.write(reinterpret_cast<const char *>(&row_count), 8);
  output.write(reinterpret_cast<const char *>(rows.data()),
               rows.size() * sizeof(Output));
  output.close();

  cout << "DONE range " << begin << " " << end << " selected " << stat_cases
       << " processed " << stat_processed << " skipped_empty "
       << stat_skipped_empty << " all " << selected.size() << " nodes "
       << stat_nodes
       << " leaves " << stat_leaves << " unique " << rows.size()
       << " recsize " << sizeof(Output) << " sec "
       << chrono::duration<double>(chrono::steady_clock::now() - started)
              .count()
       << "\n";
  return 0;
}
