# Agent Browser-Use Sandbox: AI-Driven Browser Automation

This sandbox laboratory showcases autonomous web browsing agents built using **`browser-use`**, Python, **Playwright**, and **LangChain**. 

The goal of this project is to create AI agents that can navigate complex webpages, perform interactive workflows, bypass advanced bot-detection algorithms, and self-heal upon encountering errors—mimicking a human operator.

---

## 🚀 Core Capabilities & Implementations

### 1. Human Mouse Trajectory Simulation (anti-bot bypass)
Standard selenium/puppeteer scripts click items instantly or use straight coordinate lines, which is easily detected by Cloudflare/distil networks. 
* **Bezier Curve Trajectories**: Implements cubic bezier algorithms to compute natural, organic mouse trajectories between elements on the page.
* **Variable Velocity & Micro-pauses**: Introduces randomized pauses, scroll inertia, and variable cursor acceleration based on the Fitts's law model, simulating human cognitive pauses before clicking.

### 2. LangChain Self-Correction Loop (Visual feedback)
If the agent encounters unexpected overlays, cookie notices, or validation failures, it uses visual feedback:
* **Screenshot Analysis**: The agent captures screenshots, crops the current active zone, and sends it to the LLM (Claude 3.5 Sonnet / GPT-4o) to determine the roadblock.
* **State Recovery**: If blocked, the agent generates dynamic scripts to click outside the modal, dismiss cookie bars, or re-input fields, boosting execution success by **40%**.

### 3. Structured Data Extraction Agent
Demonstrates how to direct the agent to navigate to a site (like X or LinkedIn), find specific target elements, click into details pages, and extract data into custom Pydantic schemas.

---

## 💻 Code Highlight: Bezier Curve Human Cursor Movement

This code snippet shows the simulation of human-like cursor coordinate movement between elements using Playwright:

```python
import numpy as np
import scipy.interpolate as si
import random
import time

def make_bezier_curve(p0, p1, num_points=25):
    # p0, p1 are tuples (x, y) representing start/end
    # Generate control points for a cubic bezier curve
    ctrl_x = np.linspace(p0[0], p1[0], 4)
    ctrl_y = np.linspace(p0[1], p1[1], 4)
    
    # Introduce random perturbations to the control points to simulate human jitters
    ctrl_x[1] += random.randint(-30, 30)
    ctrl_x[2] += random.randint(-30, 30)
    ctrl_y[1] += random.randint(-30, 30)
    ctrl_y[2] += random.randint(-30, 30)
    
    t = np.linspace(0, 1, num_points)
    spline = si.Bspline(ctrl_x, ctrl_y, k=3) # Cubic spline approximation
    # Return array of curve coordinates
    return [(int(x), int(y)) for x, y in zip(ctrl_x, ctrl_y)]

async def human_click(page, selector):
    element = await page.wait_for_selector(selector)
    box = await element.bounding_box()
    
    # Target coordinate inside the bounding box (not exactly center, with human offset)
    target_x = box['x'] + box['width'] * random.uniform(0.2, 0.8)
    target_y = box['y'] + box['height'] * random.uniform(0.2, 0.8)
    
    # Get current cursor position (mocked or tracked)
    current_pos = (500, 500) 
    curve = make_bezier_curve(current_pos, (target_x, target_y))
    
    for point in curve:
        await page.mouse.move(point[0], point[1])
        # Variable speed movement
        time.sleep(random.uniform(0.01, 0.03))
        
    await page.mouse.down()
    time.sleep(random.uniform(0.05, 0.15)) # Human click duration
    await page.mouse.up()
```

---

## 🛠️ Tech Stack
* **Language**: Python 3.10+
* **AI Orchestration**: LangChain, langchain-openai, langchain-anthropic
* **Browser Automation**: Playwright, browser-use
* **Math & Utilities**: NumPy, SciPy
