"""
This file implements suffix array data structures and algorithms in Python with:
- An abstract base class `SuffixArray` with Kasai’s algorithm for building the LCP array.
- Three different suffix array construction strategies:
    1. NaiveSuffixArray (O(n^2 log n)) – simple, slow.
    2. PrefixDoublingSuffixArray (O(n log^2 n)) – medium speed, efficient for most use cases.
    3. SAISSuffixArray (O(n)) – optimal, fast linear-time construction.

The file demonstrates how to build suffix arrays and their corresponding LCP arrays,
useful for string processing, pattern matching, and bioinformatics applications.
"""
#author: TrangTruong
from abc import ABC, abstractmethod

class SuffixArray(ABC):
    """
    Abstract class that captures the behavior of a suffix array.
    """

    def __init__(self, text):
        if text is None:
            raise ValueError("Text cannot be null.")
        self.T = text if isinstance(text, list) else [ord(c) for c in text]
        self.N = len(self.T)
        self.sa = None  # Suffix array
        self.lcp = None  # Longest Common Prefix array
        self._constructed_sa = False
        self._constructed_lcp = False

    def get_text_length(self):
        return len(self.T)

    def get_sa(self):
        self._build_suffix_array()
        return self.sa

    def get_lcp_array(self):
        self._build_lcp_array()
        return self.lcp

    def _build_suffix_array(self):
        if self._constructed_sa:
            return
        self.construct()
        self._constructed_sa = True

    def _build_lcp_array(self):
        if self._constructed_lcp:
            return
        self._build_suffix_array()
        self._kasai()
        self._constructed_lcp = True

    @staticmethod
    def to_int_array(s: str):
        if s is None:
            return None
        return [ord(ch) for ch in s]

    @abstractmethod
    def construct(self):
        """Concrete subclasses must implement suffix array construction"""
        pass

    def _kasai(self):
        self.lcp = [0] * self.N
        inv = [0] * self.N
        for i in range(self.N):
            inv[self.sa[i]] = i
        length = 0
        for i in range(self.N):
            if inv[i] > 0:
                k = self.sa[inv[i] - 1]
                while (i + length < self.N and
                       k + length < self.N and
                       self.T[i + length] == self.T[k + length]):
                    length += 1
                self.lcp[inv[i]] = length
                if length > 0:
                    length -= 1

    def __str__(self):
        self._build_lcp_array()
        out = ["-----i-----SA-----LCP---Suffix"]
        for i in range(self.N):
            suffix = "".join(chr(self.T[j]) for j in range(self.sa[i], self.N))
            out.append(f"{i:7d} {self.sa[i]:7d} {self.lcp[i]:7d} {suffix}")
        return "\n".join(out)

"""
class NaiveSuffixArray(SuffixArray):
    def construct(self):
        # Naive O(n log n) suffix array construction
        suffixes = [(self.T[i:], i) for i in range(self.N)]
        suffixes.sort()
        self.sa = [idx for _, idx in suffixes]

# Example
text = "banana"
arr = NaiveSuffixArray(text)
print(arr)
"""

"""
Slow (Naive O(n² log n))
Straightforward, builds actual suffixes as strings/lists and sorts them.
"""
class NaiveSuffixArray(SuffixArray):
    def construct(self):
        # Each suffix is (suffix_list, starting_index)
        suffixes = [(self.T[i:], i) for i in range(self.N)]
        suffixes.sort()  # O(n log n) comparisons, each O(n) -> O(n² log n)
        self.sa = [idx for _, idx in suffixes]

"""
Medium (Prefix-doubling O(n log² n))
Uses iterative ranking and doubling step length.
Medium speed, efficient for most use cases.
"""
class PrefixDoublingSuffixArray(SuffixArray):
    def construct(self):
        n = self.N
        k = 1
        rank = self.T[:] + [-1]  # Initial rank = character codes
        tmp = [0] * (n + 1)
        sa = list(range(n))

        while k <= n:
            sa.sort(key=lambda i: (rank[i], rank[i + k] if i + k < n else -1))
            tmp[sa[0]] = 0
            for i in range(1, n):
                prev, curr = sa[i - 1], sa[i]
                tmp[curr] = tmp[prev]
                if rank[prev] != rank[curr] or \
                   (rank[prev + k] if prev + k < n else -1) != (rank[curr + k] if curr + k < n else -1):
                    tmp[curr] += 1
            rank[:n] = tmp[:n]
            k <<= 1
            if rank[sa[-1]] == n - 1:
                break

        self.sa = sa
"""
Fast (SA-IS O(n))
Optimal, fast linear-time construction.
Implementation is long but this is a simplifies working Python version
"""
class SAISSuffixArray(SuffixArray):
    def construct(self):
        # SA-IS algorithm (simplified)
        self.sa = self._sa_is(self.T, max(self.T) + 1)

    def _sa_is(self, s, k):
        n = len(s)
        if n == 0: return []
        if n == 1: return [0]
        if n == 2: return [0, 1] if s[0] < s[1] else [1, 0]

        s = s + [0]  # Append sentinel
        n = len(s)
        sa = [-1] * n
        is_s = [0] * n
        is_lms = [0] * n

        is_s[n-1] = 1
        for i in range(n-2, -1, -1):
            if s[i] < s[i+1]:
                is_s[i] = 1
            elif s[i] == s[i+1]:
                is_s[i] = is_s[i+1]

        for i in range(1, n):
            if is_s[i] and not is_s[i-1]:
                is_lms[i] = 1

        def bucket(s, k, end=True):
            cnt = [0]*k
            for c in s: cnt[c] += 1
            sum = 0
            bkt = [0]*k
            for i in range(k):
                sum += cnt[i]
                bkt[i] = sum
            return bkt if end else [0]+bkt[:-1]

        def induce(s, sa, is_s, k):
            n = len(sa)
            bkt = bucket(s, k, end=False)
            for i in range(n):
                j = sa[i]-1
                if j >= 0 and not is_s[j]:
                    sa[bkt[s[j]]] = j
                    bkt[s[j]] += 1
            bkt = bucket(s, k, end=True)
            for i in range(n-1, -1, -1):
                j = sa[i]-1
                if j >= 0 and is_s[j]:
                    bkt[s[j]] -= 1
                    sa[bkt[s[j]]] = j

        bkt = bucket(s, k, end=True)
        for i in range(n):
            sa[i] = -1
        for i in range(n):
            if is_lms[i]:
                bkt[s[i]] -= 1
                sa[bkt[s[i]]] = i
        induce(s, sa, is_s, k)

        lms = [i for i in range(n) if is_lms[i]]
        lms2 = [i for i in sa if is_lms[i]]
        name = [0]*n
        prev, name_cnt = -1, 0
        for i in lms2:
            diff = False
            for d in range(n):
                if prev == -1 or s[i+d] != s[prev+d] or is_lms[i+d] != is_lms[prev+d]:
                    diff = True
                    break
                elif d > 0 and (is_lms[i+d] or is_lms[prev+d]):
                    break
            if diff: name_cnt += 1
            name[i] = name_cnt
            prev = i
        rec_s = [name[i] for i in lms if is_lms[i]]
        if name_cnt == len(lms):
            rec_sa = [0]*len(lms)
            for i in range(len(lms)):
                rec_sa[rec_s[i]-1] = i
        else:
            rec_sa = self._sa_is(rec_s, name_cnt+1)
        lms_order = [lms[i] for i in rec_sa]
        for i in range(n): sa[i] = -1
        bkt = bucket(s, k, end=True)
        for i in reversed(lms_order):
            bkt[s[i]] -= 1
            sa[bkt[s[i]]] = i
        induce(s, sa, is_s, k)
        return sa[1:]


