class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)   # key: letter-frequency tuple -> value: words with that frequency

        for word in strs:
            freq_arr = [0] * 26     # frequency array: slot per letter, 0 = a, ... 25 = z

            for letter in word:
                # ord gives the letter's number (a=97), minus 97 -> index 0-25
                freq_arr[ord(letter) - ord("a")] += 1

            # anagrams have the same frequency array, so they share the same key (freq_arr is the key)
            # (converted to a tuple, as lists can't be dict keys)
            groups[tuple(freq_arr)].append(word)

        return list(groups.values())  # only the groups of anagrams (i.e. the values of freq_arr), not the freq_arr keys

# Time:  O(m * n) - m words, n = longest word
# Space: O(m * n) - every word is stored