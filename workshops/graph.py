# workshops/graph.py
from typing import TypedDict

from langchain.agents import create_agent
from langchain.messages import AIMessage, HumanMessage, ToolCall, ToolMessage
from langchain.tools import tool
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

HOURS = "The North desk opens at 09:00 on weekdays."
calls = []


@tool
def hours() -> str:
    """Read the North desk weekday opening rule."""
    calls.append("hours")
    return HOURS


class ScriptedModel(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self  # This test supplies the call directly.


class State(TypedDict, total=False):
    question: str
    candidate: str
    draft: str
    observation: str
    public: str


def prepare(state):
    request = ToolCall(name="hours", args={}, id="lookup1")
    model = ScriptedModel(messages=iter([
        AIMessage(content="", tool_calls=[request]),
        AIMessage(content=state["candidate"]),
    ]))
    agent = create_agent(model=model, tools=[hours])
    result = agent.invoke({"messages": [HumanMessage(content=state["question"])]})
    messages = result["messages"]
    observed = messages[-2]
    assert isinstance(observed, ToolMessage) and observed.tool_call_id == "lookup1"
    return {"draft": messages[-1].content, "observation": observed.content}


def review(state):
    decision = interrupt({"draft": state["draft"], "source": state["observation"]})
    supported = state["draft"] == state["observation"] == HOURS
    if decision == "approve" and supported:
        return {"public": state["draft"]}
    return {"public": "withheld"}


flow = StateGraph(State)
flow.add_node("prepare", prepare)
flow.add_node("review", review)
flow.add_edge(START, "prepare")
flow.add_edge("prepare", "review")
flow.add_edge("review", END)
app = flow.compile(checkpointer=InMemorySaver())

cases = [
    ("approve", HOURS, HOURS),
    ("deny", HOURS, "withheld"),
    ("approve", HOURS.replace("09:00", "08:00"), "withheld"),
]
for i, (decision, candidate, expected) in enumerate(cases, 1):
    config = {"configurable": {"thread_id": f"review-{i}"}}
    initial = {"question": "When does the North desk open on weekdays?",
               "candidate": candidate}
    paused = app.invoke(initial, config=config)
    assert paused["__interrupt__"][0].value["draft"] == candidate
    assert "public" not in paused
    done = app.invoke(Command(resume=decision), config=config)
    assert done["public"] == expected
    assert len(calls) == i
    print(i, decision, done["public"])
