p = "README.md"
s = open(p, encoding="utf-8").read()
lock = "\U0001f513"
entry = (
    "- [Agent Gig Radar](https://oraclepromea-ai.github.io/agent-gig-radar/) "
    "`https://agent-gig-radar-pays.britishremixer.workers.dev/mcp`\n"
    "  [![Agent Gig Radar MCP connector](https://glama.ai/mcp/connectors/io.github.oraclepromea-AI/agent-gig-radar-mcp/badges/score.svg)]"
    "(https://glama.ai/mcp/connectors/io.github.oraclepromea-AI/agent-gig-radar-mcp)\n"
    "  " + lock + " - Payout verdict for 7 agent job boards, read from public ledgers: does the site pay, and is anything open now.\n"
)
anchor = "### \U0001f4bc <a name=\"jobs--careers\"></a>Jobs & Careers\n\n"
if "agent-gig-radar" in s:
    print("already present")
else:
    assert anchor in s, "anchor missing"
    s = s.replace(anchor, anchor + entry, 1)
    open(p, "w", encoding="utf-8").write(s)
    print("inserted")
