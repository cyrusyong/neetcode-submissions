class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        std::unordered_map<int, int> sum_target;

        for (size_t i = 0; i < nums.size(); i++) {
            if (sum_target.find(nums[i]) != sum_target.end()) {
                int index_one = static_cast<int>(i);
                int index_two = sum_target[nums[i]];

                if (index_one < index_two) {
                    return {index_one, index_two};
                } else {
                    return {index_two, index_one};
                }
                
            } else {
                sum_target[target - nums[i]] = i;
            }
        }
    }
};
