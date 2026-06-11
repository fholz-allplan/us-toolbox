"""
Script for NodeTutorialButton
"""
import webbrowser
import NemAll_Python_AllplanSettings
from NodeUtil.NodeBase import NodeBase

NodeBase.trace_node_name('NodeTutorialButton')


def create_node(init_data):
    """
    Create the node

    Args:
        init_data:  data for the node initialization
    """

    return NodeTutorialButton(init_data)


class NodeTutorialButton(NodeBase):
    """
    Definition of class NodeTutorialButton
    """

    def _create_output(self):
        """ Execute the node """
        return

    def on_control_event(self, _event_id):
        """ open the tutorial """
        
        usr_path = NemAll_Python_AllplanSettings.AllplanPaths.GetUsrPath()
        webbrowser.open(usr_path + self.build_ele.TutorialLink.value)
