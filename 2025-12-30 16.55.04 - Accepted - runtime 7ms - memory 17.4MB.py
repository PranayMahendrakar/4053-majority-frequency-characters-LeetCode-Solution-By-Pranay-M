class Solution:
    def majorityFrequencyGroup(self, s: str) -> str:
        from collections import Counter
        freq = Counter(s)
        # Group characters by their frequency
        freq_groups = {}
        for char, count in freq.items():
            if count not in freq_groups:
                freq_groups[count] = []
            freq_groups[count].append(char)
        
        # Find majority group (most distinct chars, tiebreaker: larger frequency)
        max_distinct = -1
        best_freq = -1
        for f, chars in freq_groups.items():
            if len(chars) > max_distinct or (len(chars) == max_distinct and f > best_freq):
                max_distinct = len(chars)
                best_freq = f
        
        return ''.join(freq_groups[best_freq])