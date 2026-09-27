import java.util.HashMap;
class Solution {
    public int solution(int[] nums) {
        int answer = 0;
        HashMap <Integer, Integer> hm = new HashMap<>();
        
        for(Integer i : nums){
            hm.put(i,hm.getOrDefault(i,0)+1);
        }
        return Math.min(hm.size(),nums.length/2);
    }
}