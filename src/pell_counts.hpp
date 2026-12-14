#pragma once
// Exact ordered triple counts for the Pell supports. Reflection reverses
// a whole row of answers, so only the bit-zero child formulas are needed.
#include <algorithm>
#include <array>
#include <cstdint>
#include <map>
#include <stdexcept>
#include <utility>
#include <vector>
namespace pell {
using Col = std::vector<int>;
using Pair = std::pair<int, int>;
using Position = std::pair<int64_t, int>;
using Key = std::array<Position, 3>;

struct Counts {
  int d, n, N, top;
  // During a large search accumulate upper levels straight into the
  // result. Reuse the lower buffers between consecutive columns.
  int cache_limit = 23;
  std::vector<Col> spare[24];
  int p[24] = {1, 3};
  int64_t width[24][2] = {{1, 2}};
  std::map<Key, Col> memo[24];

  Counts(int depth, int mod, int t) : d(depth), n(mod), top(t) {
    if (d < 2 || d > 23 || (d == 23 && top))
      throw std::invalid_argument("depth");
    N = 1 << (d - 1);
    int h = 0;
    for (int k = 1; k <= d; k++) {
      if (k >= 2)
        p[k] = 2 * p[k - 1] + p[k - 2];
      h += p[k];
      width[k][0] = p[k] + h;
      width[k][1] = width[k][0] + p[k - 1];
    }
    if (n && (n < width[d][top] || n % 3 == 0))
      throw std::invalid_argument("modulus");
  }

  // State consists of three translated blocks, all with the same word.
  // Reflect all three simultaneously and reverse the word index to
  // calculate the second half from unflipped expansions.
  void add(int k, Key z, int *dst, bool reverse = false) {
    int64_t lo = z[0].first, hi = lo + width[k][z[0].second];
    for (auto [x, t] : z) {
      lo = std::max(lo, x);
      hi = std::min(hi, x + width[k][t]);
    }
    if (hi <= lo)
      return;
    if (!k) {
      *dst += hi - lo;
      return;
    }
    for (auto &pt : z)
      pt.first -= lo;
    std::sort(z.begin(), z.end());
    int size = 1 << k, half = size / 2;
    // A reversed parent exchanges the two halves and reverses each
    // child. Above the cutoff we can accumulate directly in that order.
    const bool direct = k > cache_limit;
    Col *out = nullptr;
    bool fresh = true;
    if (!direct) {
      auto entry = memo[k].try_emplace(z);
      out = &entry.first->second;
      fresh = entry.second;
    }
    if (fresh) {
      if (!direct) {
        if (!spare[k].empty()) {
          out->swap(spare[k].back());
          spare[k].pop_back();
        }
        out->assign(size, 0);
      }
      for (int f = 0; f < 2; f++) {
        Position options[3][3];
        for (int i = 0; i < 3; i++) {
          auto [x, t] = z[i];
          if (f)
            x = -x - width[k][t];
          options[i][0] = {x, 0};
          options[i][1] = {x + p[k] + (t ? 0 : p[k - 1]), t ? 0 : 1};
          options[i][2] = {x + p[k] + 2 * p[k - 1], 1};
        }
        for (int i = 0; i < 2 + z[0].second; i++)
          for (int j = 0; j < 2 + z[1].second; j++)
            for (int l = 0; l < 2 + z[2].second; l++)
              add(k - 1, {options[0][i], options[1][j], options[2][l]},
                  direct ? dst + (f ^ reverse) * half : out->data() + f * half,
                  direct ? f ^ reverse : f);
      }
    }
    if (direct)
      return;
    if (reverse)
      for (int i = 0; i < size; i++)
        dst[i] += (*out)[size - 1 - i];
    else
      for (int i = 0; i < size; i++)
        dst[i] += (*out)[i];
  }
  Col column(int a, int b) {
    if (a < 1 || b < 1 || int64_t(a) + b >= (n ? n : width[d][top]))
      throw std::invalid_argument("offsets");
    Col arr(2 * N);
    // Lift in circular order from the first point. The first, second
    // or third gap is the one crossing the cut.
    auto lift = [&](int64_t x, int64_t y) {
      add(d, Key{Position{0, top}, Position{-x, top}, Position{-x - y, top}},
          arr.data());
    };
    lift(a, b);
    int64_t c = int64_t(n) - a - b;
    if (n) {
      lift(b, c);
      lift(c, a);
    }
    if (a != b && a != c && b != c)
      for (int i = 0; i < N; i++)
        arr[i] += arr[2 * N - 1 - i];
    arr.resize(N);
    for (int k = 1; k <= d; k++) {
      if (cache_limit < d && k >= 8)
        for (auto &entry : memo[k])
          spare[k].push_back(std::move(entry.second));
      memo[k].clear();
    }
    return arr;
  }
};

} // namespace pell
