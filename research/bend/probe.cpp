// Full search over sorted singleton counts, then one representative per orbit.
// At depth d in extend(), exactly d masks larger than pairs have been added.
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>

#include <stdexcept>
using namespace std;
int j, L, cap[64], M[64], x[17], edges[17];
int pc(int a) { return __builtin_popcount((unsigned)a); }
int counts[64];
vector<int> smalls, bigs, sup[64];
using Perm = array<int, 64>;
vector<Perm> perms;
long long calls[20], pre, kept, sol;
bool paired(int a, int b) {
  if (!b)
    return true;
  while (pc(a) >= 2 * b) {
    int i = __builtin_ctz((unsigned)a);
    a ^= 1 << i;
    for (int w = edges[i] & a; w; w &= w - 1)
      if (paired(a ^ (w & -w), b - 1))
        return true;
  }
  return false;
}
bool put(int n, int v) {
  for (int z : sup[v])
    if (M[z] >= cap[z])
      return false;
  x[n] = v;
  edges[n] = 0;
  for (int i = 0; i < n; i++) {
    edges[i] &= ~(1 << n);
    if (!(v & x[i])) {
      edges[i] |= 1 << n;
      edges[n] |= 1 << i;
    }
  }
  if (paired((2 << n) - 1, j))
    return false;
  for (int z : sup[v])
    M[z]++;
  counts[v]++;
  return true;
}
void pop(int v) {
  for (int z : sup[v])
    M[z]--;
  counts[v]--;
}
struct Constraint {
  vector<pair<int, int>> f;
};
vector<Constraint> opts;
bool canonical() {
  for (auto &p : perms) {
    for (int z : smalls) {
      if (counts[p[z]] > counts[z])
        return false;
      if (counts[p[z]] < counts[z])
        break;
    }
  }
  return true;
}
long long weight(Constraint &opt, int idx, int left, int *score) {
  int w[64] = {}, any = 0;
  for (auto [z, b] : opt.f) {
    int d = b - M[z];
    if (d <= 0)
      return -1;
    if (d > left)
      continue;
    if (2520 % d)
      throw runtime_error("inexact weight");
    int a = 2520 / d;
    for (int i = idx; i < int(bigs.size()); i++) {
      int v = bigs[i];
      if (!(v & ~z)) {
        any = 1;
        w[i] = max(w[i], a);
      }
    }
  }
  if (any)
    for (int i = idx; i < int(bigs.size()); i++)
      score[i] += w[i];
  return any;
}
void extend(int n, int idx, int depth) {
  calls[depth]++;
  int score[64] = {}, active = 0;
  for (auto &opt : opts) {
    auto q = weight(opt, idx, L - n, score);
    if (!q)
      return;
    if (q > 0)
      active++;
  }
  if (!active) {
    if (j != 3 || n != 12 || counts[1] != 2)
      throw runtime_error("new obstruction");
    for (int b = 2; b <= 32; b *= 2)
      if (counts[b] + counts[b + 1] != 2)
        throw runtime_error("not a star");
    sol++;
    if (sol < 100) {
      cout << "obstruction ";
      for (int i = 0; i < n; i++)
        cout << x[i] << " ";
      cout << endl;
    }
    return;
  }
  int best = 0;
  for (int i = (int)bigs.size() - 1; i >= idx; i--) {
    best = max(score[i], best);
    if (score[i] + best * (L - n - 1) < active * 2520)
      continue;
    int v = bigs[i];
    if (put(n, v)) {
      extend(n + 1, i, depth + 1);
      pop(v);
    }
  }
}
void go(int n, int i) {
  if (i == (int)smalls.size()) {
    pre++;
    if (!canonical())
      return;
    kept++;
    extend(n, 0, 0);
    return;
  }
  int v = smalls[i];
  go(n, i + 1);
  if (i > 0 && i < 6 && counts[v] >= counts[smalls[i - 1]])
    return;
  if (put(n, v)) {
    go(n + 1, i);
    pop(v);
  }
}
int main(int argc, char **argv) {
  if (argc != 2)
    throw invalid_argument("argument 2 or 3");
  j = stoi(argv[1]);
  if (j != 2 && j != 3)
    throw invalid_argument("invalid index");
  L = 12 + j;
  for (int k = 1; k <= 5; k++)
    for (int v = 1; v < 63; v++)
      if (pc(v) == k) {
        if (k <= 2)
          smalls.push_back(v);
        else if (k <= 4)
          bigs.push_back(v);
        for (int z = 1; z <= 63; z++)
          if (!(v & ~z))
            sup[v].push_back(z);
        cap[v] = min(2 * k, k + j + 2);
      }
  cap[63] = L;
  array<int, 6> a{1, 2, 4, 8, 16, 32};
  do {
    Perm p{};
    for (int v = 1; v < 64; v++)
      for (int k = 0; k < 6; k++)
        if (v >> k & 1)
          p[v] |= a[k];
    perms.push_back(p);
  } while (next_permutation(a.begin(), a.end()));
  for (int w = 1; w < 63; w++)
    if (pc(w) == j) {
      Constraint o;
      for (int z = 1; z < 63; z++) {
        int b = pc(z) + (j == 2 ? 4 : 3) * pc(z & w) + 1;
        if (b <= cap[z]) {
          if (pc(z) > 4 || b > 8)
            throw runtime_error("omitted mask");
          o.f.emplace_back(z, b);
        }
      }
      opts.push_back(o);
    }
  go(0, 0);
  cout << "j " << j << " sorted private counts " << pre << " canonical " << kept
       << " nodes by depth";
  for (auto k : calls)
    if (k)
      cout << " " << k;
  cout << " exceptions " << sol << endl;
  if (sol != (j == 2 ? 0 : 4) || kept != (j == 2 ? 640 : 3293) ||
      pre != (j == 2 ? 82360 : 495092))
    throw runtime_error("unexpected result");
  cout << "PASS" << endl;
}
