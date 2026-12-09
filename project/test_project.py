from project import split_into_chunks, find_relevant, build_prompt


def test_split_into_chunks():
    text = "GitHub stores code.\n\nAI is a field of computer science.\n\n\n"
    assert split_into_chunks(text) == ["GitHub stores code.", "AI is a field of computer science."]
    assert split_into_chunks("") == []


def test_find_relevant():
    chunks = ["Git saves code.", "A neural network has layers.", "CSV stores tables."]
    assert find_relevant(chunks, "What is a neural network?") == ["A neural network has layers."]
    assert find_relevant(chunks, "pizza recipe") == []


def test_build_prompt():
    prompt = build_prompt(["Git saves code."], "what is git?")
    assert "Git saves code." in prompt
    assert "what is git?" in prompt
