import asyncio
from droidrun import DroidAgent, DroidrunConfig, LLMProfile

async def main():
    config = DroidrunConfig(
        llm_profiles={
            "app_opener": LLMProfile(
                provider="OpenRouter",
                model="mistralai/devstral-2512:free",
                temperature=0.2,
            ),
            "codeact": LLMProfile(
                provider="OpenRouter",
                model="mistralai/devstral-2512:free",
                temperature=0.2,
            ),
        }
    )

    agent = DroidAgent(
        goal="Open YouTube and go to watch history",
        config=config,
    )

    result = await agent.run()

    print(f"Success: {result.success}")
    print(f"Reason: {result.reason}")
    print(f"Steps: {result.steps}")

if __name__ == "__main__":
    asyncio.run(main())
