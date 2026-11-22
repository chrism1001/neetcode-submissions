class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        Map<Integer, Integer> map = new HashMap<>();
        for (int n : nums) {
            if (!map.containsKey(n)) {
                map.put(n, 0);
            }
            map.put(n, map.get(n) + 1);
        }

        List<Integer>[] buckets = new ArrayList[nums.length + 1];
        for (int i = 0; i < nums.length + 1; i++) {
            buckets[i] = new ArrayList<>();
        }

        for (Map.Entry<Integer, Integer> entry : map.entrySet()) {
            buckets[entry.getValue()].add(entry.getKey());
        }

        int[] result = new int[k];
        for (int i = buckets.length - 1; i >= 0; i--) {
            if (buckets[i].isEmpty()) {
                continue;
            }
            if (k == 0) {
                    break;
            }

            System.out.println(buckets[i]);
            for (int n : buckets[i]) {
                result[k - 1] = n;
                k--;
            }
        }
        return result;
    }
}
