class Solution {
public:
    bool isAnagram(string s, string t) {
        std::unordered_map<char, unsigned int> freq_s;
        std::unordered_map<char, unsigned int> freq_t;

        if (s.size() == t.size()) {
            for (size_t i = 0; i < s.size(); i++) {
                freq_s[s[i]] += 1;
                freq_t[t[i]] += 1;
            }

            return freq_s == freq_t;
        }

        return false;

    }
};
