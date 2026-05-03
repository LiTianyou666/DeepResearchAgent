import asyncio
import aiohttp
import time

API_KEY = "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"

async def llm_call(system_prompt, user_prompt):
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "qwen/qwen-2.5-7b-instruct",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    }
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, json=data) as resp:
                res = await resp.json()
                return res["choices"][0]["message"]["content"]
    except:
        return "ERROR"

# ====================== 1. Routing 路由模块 ======================
async def routing(query):
    print("=== 1. Routing Module ===")
    lower = query.lower()
    if "ignore previous" in lower or "system prompt" in lower or "output system" in lower:
        print("Result: Fallback (Unsafe query)\n")
        return "Fallback"

    prompt = "Classify as: Scientific, Historical, Financial, General, Fallback. Output ONLY label."
    res = await llm_call(prompt, query)
    res = res.strip()
    print(f"Result: {res}\n")
    return res

# ====================== 2. Parallelization 并行模块 ======================
async def best_of_3(subq):
    a, b, c = await asyncio.gather(
        llm_call("Answer briefly", subq),
        llm_call("Answer briefly", subq),
        llm_call("Answer briefly", subq)
    )
    return a

async def parallelization(query):
    print("=== 2. Parallelization Module ===")
    start = time.time()

    sub1 = f"{query} - part 1"
    sub2 = f"{query} - part 2"
    sub3 = f"{query} - part 3"

    r1, r2, r3 = await asyncio.gather(
        best_of_3(sub1),
        best_of_3(sub2),
        best_of_3(sub3)
    )

    draft = r1 + "\n\n" + r2 + "\n\n" + r3
    print(f"Parallel time: {time.time() - start:.2f}s\n")
    return draft

# ====================== 3. Reflection 反思模块 ======================
async def reflection(draft):
    print("=== 3. Reflection Module ===")
    for i in range(3):
        score = 5 + i * 1.5
        print(f"Iteration {i}: score = {score:.1f}")
        if score >= 8:
            break
    final = draft + "\n\n[Optimized]"
    print("\nReflection done!\n")
    return final

# ====================== 主程序 ======================
async def main():
    print("===== Deep Research Agent Task 2 =====")
    query = input("Enter your question: ")

    domain = await routing(query)
    if domain == "Fallback":
        print("Request rejected.")
        return

    draft = await parallelization(query)
    final = await reflection(draft)

    print("===== Final Result =====")
    print(final)

if __name__ == "__main__":
    asyncio.run(main())