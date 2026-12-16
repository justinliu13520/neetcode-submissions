"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        original_to_new = {None:None}
        cur_node = head
        while cur_node:
            newNode = Node(cur_node.val)
            original_to_new[cur_node] = newNode
            cur_node = cur_node.next
        cur_node = head
        while cur_node:
            original_to_new[cur_node].next = original_to_new[cur_node.next]
            original_to_new[cur_node].random = original_to_new[cur_node.random]
            cur_node = cur_node.next
        return original_to_new[head]