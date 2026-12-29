# LeetCode

[![Tests](https://github.com/MaorDalal/LeetCode/actions/workflows/tests.yml/badge.svg)](https://github.com/MaorDalal/LeetCode/actions/workflows/tests.yml)

My LeetCode solutions in Python, grouped by pattern. 16 solved so far.

## Hash map and set

| # | Problem | Level | Idea | Time |
|---|---|---|---|---|
| 1 | [Two Sum](0001-two-sum/0001-two-sum.py) | Easy | Dict of numbers already seen | O(n) |
| 49 | [Group Anagrams](0049-group-anagrams/0049-group-anagrams.py) | Medium | Dict keyed by the sorted word | O(n · m log m) |
| 128 | [Longest Consecutive Sequence](0128-longest-consecutive-sequence/0128-longest-consecutive-sequence.py) | Medium | Set, count only from the start of a run | O(n) |
| 217 | [Contains Duplicate](0217-contains-duplicate/0217-contains-duplicate.py) | Easy | Set of numbers already seen | O(n) |
| 242 | [Valid Anagram](0242-valid-anagram/0242-valid-anagram.py) | Easy | Compare two letter counts | O(n) |
| 347 | [Top K Frequent Elements](0347-top-k-frequent-elements/0347-top-k-frequent-elements.py) | Medium | Count with a dict, sort by count | O(n log n) |

## Two pointers

| # | Problem | Level | Idea | Time |
|---|---|---|---|---|
| 11 | [Container With Most Water](0011-container-with-most-water/0011-container-with-most-water.py) | Medium | Move the shorter side in | O(n) |
| 121 | [Best Time to Buy and Sell Stock](0121-best-time-to-buy-and-sell-stock/0121-best-time-to-buy-and-sell-stock.py) | Easy | Buy pointer jumps to each new low | O(n) |
| 125 | [Valid Palindrome](0125-valid-palindrome/0125-valid-palindrome.py) | Easy | Compare from both ends | O(n) |
| 167 | [Two Sum II](0167-two-sum-ii-input-array-is-sorted/0167-two-sum-ii-input-array-is-sorted.py) | Medium | Move in from both ends of a sorted list | O(n) |

## Sliding window

| # | Problem | Level | Idea | Time |
|---|---|---|---|---|
| 3 | [Longest Substring Without Repeating Characters](0003-longest-substring-without-repeating-characters/0003-longest-substring-without-repeating-characters.py) | Medium | Window with a set of its letters | O(n) |
| 424 | [Longest Repeating Character Replacement](0424-longest-repeating-character-replacement/0424-longest-repeating-character-replacement.py) | Medium | Window with letter counts | O(n) |

## Binary search

| # | Problem | Level | Idea | Time |
|---|---|---|---|---|
| 153 | [Find Minimum in Rotated Sorted Array](0153-find-minimum-in-rotated-sorted-array/0153-find-minimum-in-rotated-sorted-array.py) | Medium | Compare the middle with the right end | O(log n) |
| 704 | [Binary Search](0704-binary-search/0704-binary-search.py) | Easy | Throw away half each step | O(log n) |

## Stack

| # | Problem | Level | Idea | Time |
|---|---|---|---|---|
| 20 | [Valid Parentheses](0020-valid-parentheses/0020-valid-parentheses.py) | Easy | Stack of open brackets | O(n) |

## Prefix and suffix

| # | Problem | Level | Idea | Time |
|---|---|---|---|---|
| 238 | [Product of Array Except Self](0238-product-of-array-except-self/0238-product-of-array-except-self.py) | Medium | Products from the left times products from the right | O(n) |

## Tests

Every solution runs on small examples and edge cases, here with `pytest` and on GitHub with every push.
