import time
import random
import numpy as np
import scipy.interpolate as si
from langchain_openai import ChatOpenAI
from browser_use import Agent, Browser, BrowserConfig

# Human bezier trajectory calculator
def get_bezier_curve(p0, p1, steps=30):
    ctrl_x = np.linspace(p0[0], p1[0], 4)
    ctrl_y = np.linspace(p0[1], p1[1], 4)
    
    # Add human jitter to middle control points
    ctrl_x[1] += random.randint(-40, 40)
    ctrl_x[2] += random.randint(-40, 40)
    ctrl_y[1] += random.randint(-40, 40)
    ctrl_y[2] += random.randint(-40, 40)
    
    t = np.linspace(0, 1, steps)
    # Cubic spline approximation
    return [(int(x), int(y)) for x, y in zip(ctrl_x, ctrl_y)]

# Run browser-use agent
def run_agent():
    print("Starting agent browser control simulation...")
    # Initialize the LLM
    llm = ChatOpenAI(model="gpt-4o")
    
    # Initialize browser config
    config = BrowserConfig(headless=False)
    browser = Browser(config=config)
    
    # Define agent goal
    agent = Agent(
        task="Go to github.com/trending, extract the top 3 projects, and print their names.",
        llm=llm,
        browser=browser
    )
    
    # Run loop
    import asyncio
    asyncio.run(agent.run())

if __name__ == '__main__':
    run_agent()
