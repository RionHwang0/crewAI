from crewai.agents.agent_executor import _count_words


def test_count_words_counts_mixed_script_tokens() -> None:
    assert _count_words("hello世界") == 3
    assert _count_words("hello 世界") == 3
    assert _count_words("...") == 0




