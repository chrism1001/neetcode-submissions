class Solution {
    public boolean hasDuplicate(int[] nums) {
        Set<Integer> set = new HashSet<>();
        for (int x : nums) {
            if (set.contains(Integer.valueOf(x))) {
                return true;
            }
            set.add(Integer.valueOf(x));
        }

        return false;
    }
}