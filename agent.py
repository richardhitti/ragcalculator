# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Demo Calculator: A coordinator agent that delegates tasks to sub-agents."""

import os
import dotenv
import vertexai
from google.adk.agents import LlmAgent
from google.adk.tools import AgentTool
from . import subagents, prompt

# Load environment variables and initialize Vertex AI
dotenv.load_dotenv()
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
os.environ["GOOGLE_CLOUD_PROJECT"] = PROJECT_ID
os.environ["GOOGLE_CLOUD_LOCATION"] = LOCATION
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"
vertexai.init(project=PROJECT_ID, location=LOCATION)

MODEL = "gemini-2.5-pro"

# The root_agent is a coordinator that delegates tasks to specialist sub-agents.
root_agent = LlmAgent(
    name="coordinator",
    model=MODEL,
    description=(
        "A coordinator agent that understands a user's request and delegates "
        "it to the appropriate specialist agent, either for health calculations "
        "to the calculator agent or queries and questions to the documentation_search"
    ),
    instruction=prompt.COORDINATOR_PROMPT,
    sub_agents =[
        subagents.demo_calculator_agent,
    ],
    tools=[AgentTool(subagents.documentation_agent)]
)
