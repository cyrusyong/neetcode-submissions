class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        std::set<int> seen;

        for (int n : nums) {
            auto [iterator, inserted] = seen.insert(n);

            if (!inserted) {
                return true;
            }
        }

        return false;
    }
};