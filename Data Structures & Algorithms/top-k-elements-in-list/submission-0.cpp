class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        std::unordered_map<int, int> freq;
        std::priority_queue<std::pair<int, int>> pq;
        std::vector<int> result;

        for (const auto& num : nums) {
            freq[num] += 1;
        }

        for (const auto& [key, value] : freq) {
            pq.push({value, key});
        }

        for (size_t i = 0; i < k; i++) {
            result.push_back(pq.top().second);
            pq.pop();
        }

        return result;


        
    }
};
