// Time Complexity : O(N), where N is the number of nodes.
// Space Complexity : O(N) in the worst case.
// Did this code successfully run on Leetcode : yes
// Any problem you faced while coding this :

// Approach: Use BFS with a queue to traverse the tree level by level,
// find the maximum value at each level and add it to the result list.

/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    public List<Integer> largestValues(TreeNode root) {
        Queue<TreeNode> queue = new LinkedList<>();
        List<Integer> result = new ArrayList<>();
        if(root == null) return result;

        queue.add(root);
        while(!queue.isEmpty()){
            int max = Integer.MIN_VALUE;
            int size = queue.size();
            for(int i =0; i< size; i++){
                TreeNode curr = queue.poll();
                max = Math.max(max, curr.val);
                if(curr.left != null){
                    queue.add(curr.left);
                }
                if(curr.right != null){
                    queue.add(curr.right);
                }
            }
            result.add(max);
        }
        return result;
    }
}

