"""
Script for NodeListPop
"""

from NodeUtil import NodeBase, NodeFunctionUtil


NodeBase.trace_node_name('NodeGetViewWorldProjection')

def create_node(init_data):
    """
    Create the node

    Args:
        init_data:  data for the node initialization
    """

    return NodeGetViewWorldProjection(init_data)


class NodeGetViewWorldProjection(NodeBase):
    """
    Definition of class NodeGetViewWorldProjection
    """

    def _create_output(self):
        """
        Get the view to world projection
        """

        self.build_ele.ViewWorldProjection.value = self.coord_input.GetViewWorldProjection()
        return
