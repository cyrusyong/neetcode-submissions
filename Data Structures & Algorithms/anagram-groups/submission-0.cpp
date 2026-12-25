class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        std::unordered_map<string, vector<string>> groups;

        for (const string& s : strs) {
            string key = s;
            sort(key.begin(), key.end());
            groups[key].push_back(s);
        }

        std::vector<vector<string>> result;

        for(auto& [key, value] : groups) {
            result.push_back(std::move(value));
        }

        return result;
    }
};
