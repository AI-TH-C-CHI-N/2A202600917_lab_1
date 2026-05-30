"""
Day 1 — LLM API Foundation
AICB-P1: AI Practical Competency Program, Phase 1

Instructions:
    1. Fill in every section marked with TODO.
    2. Do NOT change function signatures.
    3. Copy this file to solution/solution.py when done.
    4. Run: pytest tests/ -v
"""
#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
import os
import time
from typing import Any, Callable

# ---------------------------------------------------------------------------
# Estimated costs per 1K OUTPUT tokens (USD) — update if pricing changes
# ---------------------------------------------------------------------------
COST_PER_1K_OUTPUT_TOKENS = {
    "gpt-4o": 0.010,
    "gpt-4o-mini": 0.0006,
}

OPENAI_MODEL = "gpt-4o"
OPENAI_MINI_MODEL = "gpt-4o-mini"


# ---------------------------------------------------------------------------
# Task 1 — Call GPT-4o
# ---------------------------------------------------------------------------
def call_openai(
   prompt:str,
   model:str=OPENAI_MODEL,
   temperature:float=0.7,
   top_p:float=0.9,
   max_tokens:int=256,

  
) -> tuple[str, float]:
    """
    Call the OpenAI Chat Completions API and return the response text + latency.

    Args:
        prompt:      The user message to send.
        model:       The OpenAI model to use (default: gpt-4o).
        temperature: Sampling temperature (0.0 – 2.0).
        top_p:       Nucleus sampling threshold.
        max_tokens:  Maximum number of tokens to generate.

    Returns:
        A tuple of (response_text: str, latency_seconds: float).

    Hint:
        from openai import OpenAI
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    """
    from openai import OpenAI 
    client = OpenAI(
        api_key=os.getenv("OPENAI_API_KEY")
    )
    start_time=time.time()
    response =client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
    )
    latency=max(time.time()-start_time,1e-6)
    text=response.choices[0].message.content if response.choices else""
    return text,latency

   


# ---------------------------------------------------------------------------
# Task 2 — Call GPT-4o-mini
# ---------------------------------------------------------------------------
def call_openai_mini(
    prompt:str,
    temperature:float=0.7,
    top_p:float=0.9,
    max_tokens:int=256,
   
) -> tuple[str, float]:
    """
    Call the OpenAI Chat Completions API using gpt-4o-mini and return the
    response text + latency.

    Args:
        prompt:      The user message to send.
        temperature: Sampling temperature (0.0 – 2.0).
        top_p:       Nucleus sampling threshold.
        max_tokens:  Maximum number of tokens to generate.

    Returns:
        A tuple of (response_text: str, latency_seconds: float).

    Hint:
        Reuse call_openai() by passing model=OPENAI_MINI_MODEL.
    """
    return call_openai(
    prompt=prompt,
    model=OPENAI_MINI_MODEL,
    temperature=temperature,
    top_p=top_p,
    max_tokens=max_tokens,
  )

# ---------------------------------------------------------------------------
# Task 3 — Compare GPT-4o vs GPT-4o-mini
# ---------------------------------------------------------------------------
def compare_models(prompt: str) -> dict:
    """
    Call both gpt-4o and gpt-4o-mini with the same prompt and return a
    comparison dictionary.

    Args:
        prompt: The user message to send to both models.

    Returns:
        A dict with keys:
            - "gpt4o_response":      str
            - "mini_response":       str
            - "gpt4o_latency":       float
            - "mini_latency":        float
            - "gpt4o_cost_estimate": float  (estimated USD for the response)

    Hint:
        Cost estimate = (len(response.split()) / 0.75) / 1000 * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]
        (0.75 words ≈ 1 token is a rough approximation)
    """
    gpt4o_response, gpt4o_latency= call_openai(prompt=prompt,model=OPENAI_MODEL)
    mini_response, mini_latency= call_openai_mini(prompt=prompt)
    gpt4o_tokens_est =len(gpt4o_response.split())/0.75
    gpt4o_cost_estimate =(gpt4o_tokens_est/1000)* COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]
    return {
        "gpt4o_response":gpt4o_response,
        "mini_response":mini_response,
        "gpt4o_latency":gpt4o_latency,
        "mini_latency":mini_latency,
        "gpt4o_cost_estimate":gpt4o_cost_estimate,
    }
# ---------------------------------------------------------------------------
# Task 4 — Streaming chatbot with conversation history
# ---------------------------------------------------------------------------
def streaming_chatbot() -> None:
    """
    Run an interactive streaming chatbot in the terminal.

    Behaviour:
        - Streams tokens from OpenAI as they arrive (print each chunk).
        - Maintains the last 3 conversation turns in history.
        - Typing 'quit' or 'exit' ends the loop.

    Hints:
        - Keep a list `history` of {"role": ..., "content": ...} dicts.
        - Use stream=True in client.chat.completions.create() and iterate:
            for chunk in stream:
                delta = chunk.choices[0].delta.content or ""
                print(delta, end="", flush=True)
        - After each turn, append the assistant reply to history.
        - Trim history to the last 3 turns: history = history[-3:]
    """
    from openai import OpenAI
    client=OpenAI(
        api_key=os.getenv("OPENAI_API_KEY")

    )
    history=[]
    while True:
        try:
            user_input=input("You: ")
            if user_input.strip().lower() in ["quit","exit"]:
                print("Exiting chatbot. Goodbye!")
                break
            history.append({"role":"user","content":user_input})
            if len(history)>6:
                history=history[-6:]
            print("Bot",end="",flush=True) # end="" to stay on the same line, flush=True to print immediately
            stream=client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=history,
                stream=True,
            )
            full_response=""
            for chunk in stream:
                if getattr(chunk.choices[0].delta,"content",None): # getattr to avoid AttributeError if delta or content is missing
                    delta=chunk.choices[0].delta.content
                    full_response+=delta
                    print(delta,end="",flush=True)
            print()
            history.append({"role":"assistant","content":full_response})
        except Exception as e:
            print(f"\nError: {e}. Please try again.")


# ---------------------------------------------------------------------------
# Bonus Task A — Retry with exponential backoff
# ---------------------------------------------------------------------------
def retry_with_backoff(
    fn:Callable,
    max_retries:int=3,
    base_delay:float=0.1,
   
) -> Any:
    """
    Call fn(). If it raises an exception, retry up to max_retries times
    with exponential backoff (base_delay * 2^attempt).

    Args:
        fn:          Zero-argument callable to execute.
        max_retries: Maximum number of retry attempts.
        base_delay:  Initial delay in seconds before the first retry.

    Returns:
        The return value of fn() on success.

    Raises:
        The last exception raised by fn() after all retries are exhausted.
    """
    attempts=0
    while True:
        try:
            return fn()
        except Exception as e:
            attempts+=1
            if attempts>max_retries:
                raise e
            delay=base_delay*(2**(attempts-1))
            print(f"Attempt {attempts} failed with error: {e}. Retrying in {delay:.2f} seconds...")
            time.sleep(delay)
  

# ---------------------------------------------------------------------------
# Bonus Task B — Batch compare
# ---------------------------------------------------------------------------
def batch_compare(prompts: list[str]) -> list[dict]:
    """
    Run compare_models on each prompt in the list.

    Args:
        prompts: List of prompt strings.

    Returns:
        List of dicts, each being the compare_models result with an extra
        key "prompt" containing the original prompt string.

    """
  
    results=[]
    for p in prompts:
        result=compare_models(p)
        result["prompt"]=p
        results.append(result)
    return results

# ---------------------------------------------------------------------------
# Bonus Task C — Format comparison table
# ---------------------------------------------------------------------------
def format_comparison_table(results: list[dict]) -> str:
    """
    Format a list of compare_models results as a readable text table.

    Args:
        results: List of dicts as returned by batch_compare.

    Returns:
        A formatted string table with columns:
        Prompt | GPT-4o Response | Mini Response | GPT-4o Latency | Mini Latency

    Hint:
        Truncate long text to 40 characters for readability.
    """
  
    output="| Prompt | GPT-4o Response | Mini Response | GPT-4o Latency (s) | Mini Latency (s) |\n"
    for r in results:
        p=r.get("prompt","")[:40].replace("\n"," ") # Truncate and replace newlines
        g=r.get("gpt4o_response","")[:40].replace("\n"," ")
        m=r.get("mini_response","")[:40].replace("\n"," ")
        gl=r.get("gpt4o_latency",0)
        ml=r.get("mini_latency",0)
        output+=f"| {p} | {g} | {m} | {gl:.2f} | {ml:.2f} |\n"
    return "\n"+output

# ---------------------------------------------------------------------------
# Entry point for manual testing
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_prompt = "Explain the difference between temperature and top_p in one sentence."
    print("=== Comparing models ===")
    result = compare_models(test_prompt)
    for key, value in result.items():
        print(f"{key}: {value}")

    print("\n=== Starting chatbot (type 'quit' to exit) ===")
    streaming_chatbot()
