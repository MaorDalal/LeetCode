"""Runs every solution on small examples and edge cases."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def load(number):
    """The Solution of a problem. Folder names are no module names, so load the file by path."""
    [path] = ROOT.glob(f"{number:04d}-*/*.py")
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()


# problem number, method, arguments, expected result
CASES = [
    (1, "twoSum", ([2, 7, 11, 15], 9), [0, 1]),
    (1, "twoSum", ([3, 3], 6), [0, 1]),
    (1, "twoSum", ([-1, 5, 2, -4], -5), [0, 3]),
    (3, "lengthOfLongestSubstring", ("abcabcbb",), 3),
    (3, "lengthOfLongestSubstring", ("abba",), 2),
    (3, "lengthOfLongestSubstring", ("",), 0),
    (11, "maxArea", ([1, 8, 6, 2, 5, 4, 8, 3, 7],), 49),
    (11, "maxArea", ([1, 1],), 1),
    (20, "isValid", ("()[]{}",), True),
    (20, "isValid", ("([)]",), False),
    (20, "isValid", ("(",), False),
    (20, "isValid", (")",), False),
    (121, "maxProfit", ([7, 1, 5, 3, 6, 4],), 5),
    (121, "maxProfit", ([5, 4, 3],), 0),
    (125, "isPalindrome", ("A man, a plan, a canal: Panama",), True),
    (125, "isPalindrome", ("0P",), False),
    (125, "isPalindrome", (" ",), True),
    (128, "longestConsecutive", ([100, 4, 200, 1, 3, 2],), 4),
    (128, "longestConsecutive", ([1, 2, 2, 3],), 3),
    (128, "longestConsecutive", ([],), 0),
    (153, "findMin", ([3, 4, 5, 1, 2],), 1),
    (153, "findMin", ([1, 2, 3],), 1),
    (153, "findMin", ([2, 1],), 1),
    (167, "twoSum", ([2, 7, 11, 15], 9), [1, 2]),
    (167, "twoSum", ([-1, 0], -1), [1, 2]),
    (217, "containsDuplicate", ([1, 2, 3, 1],), True),
    (217, "containsDuplicate", ([1, 2, 3],), False),
    (238, "productExceptSelf", ([1, 2, 3, 4],), [24, 12, 8, 6]),
    (238, "productExceptSelf", ([0, 2, 0],), [0, 0, 0]),
    (242, "isAnagram", ("anagram", "nagaram"), True),
    (242, "isAnagram", ("aab", "abb"), False),
    (242, "isAnagram", ("ab", "abc"), False),
    (424, "characterReplacement", ("AABABBA", 1), 4),
    (424, "characterReplacement", ("ABAB", 2), 4),
    (704, "search", ([-1, 0, 3, 5, 9, 12], 9), 4),
    (704, "search", ([-1, 0, 3, 5, 9, 12], 2), -1),
    (704, "search", ([5], 5), 0),
]

# The answer may come in any order, so these are sorted before they are compared.
ANY_ORDER = [
    (49, "groupAnagrams", (["eat", "tea", "tan", "ate", "nat", "bat"],),
     [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]),
    (49, "groupAnagrams", ([""],), [[""]]),
    (347, "topKFrequent", ([1, 1, 1, 2, 2, 3], 2), [1, 2]),
    (347, "topKFrequent", ([7], 1), [7]),
]


def in_order(answer):
    return sorted(sorted(item) if isinstance(item, list) else item for item in answer)


@pytest.mark.parametrize("number, method, arguments, expected", CASES)
def test_answer(number, method, arguments, expected):
    assert getattr(load(number), method)(*arguments) == expected


@pytest.mark.parametrize("number, method, arguments, expected", ANY_ORDER)
def test_answer_in_any_order(number, method, arguments, expected):
    assert in_order(getattr(load(number), method)(*arguments)) == expected


def test_every_solution_is_tested():
    solved = {int(path.name[:4]) for path in ROOT.glob("[0-9][0-9][0-9][0-9]-*")}
    assert solved == {case[0] for case in CASES + ANY_ORDER}
