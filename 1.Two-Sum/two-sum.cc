#include <iostream>
#include <vector>
#include <unordered_map>

using namespace std;

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
    
        unordered_map<int, int> number_checked; 

        for (int i = 0; i < nums.size(); ++i) {
            int difference = target - nums[i];

            if (number_checked.find(difference) != number_checked.end()) {
                return {number_checked[difference], i};
            }
            else
            number_checked[nums[i]] = i;
        }

    }
};

int main() {
    Solution sol;

    vector<int> nums = {2, 7, 11, 15};
    int target = 9;
    vector<int> result1 = sol.twoSum(nums, target);

    for (int index : result1) {
        cout << index << " ";
    }
    cout << endl;

    return 0;
}
