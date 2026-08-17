from graph.workflow import Workflow


def create_graph(assistant):

    workflow = Workflow(
        assistant
    )

    return workflow.workflow