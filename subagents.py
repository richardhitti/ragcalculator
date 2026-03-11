# Copyright 2026 Google LLC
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

"""Specialized sub-agents for the Demo calculator application."""

import os
from google.adk.agents import LlmAgent
from google.adk.tools import VertexAiSearchTool
from . import tools, prompt

# Constants required for agent and tool initialization
MODEL = "gemini-2.5-pro"
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
DOCS_DATASTORE_ID = os.getenv("DOCS_DATASTORE_ID", "your_docs_datastore_id")  # Replace with your actual datastore ID

# Tool for documentation search
docs_datastore_path = (
    f"projects/{PROJECT_ID}/locations/global/collections/default_collection/"
    f"dataStores/{DOCS_DATASTORE_ID}"
)
documentation_tool = VertexAiSearchTool(data_store_id=docs_datastore_path)

# Demo Calculator Agent
demo_calculator_agent = LlmAgent(
    name="demo_calculator_agent",
    model=MODEL,
    description="Calculates health related estimations.",
    instruction=prompt.CALCULATOR_PROMPT,
    tools=[tools.calculator_tool],
)

# Documentation Agent
documentation_agent = LlmAgent(
    name="documentation_search",
    model=MODEL,
    description="Answers questions by searching internal documentation.",
    instruction=prompt.DOCUMENTATION_PROMPT,
    tools=[documentation_tool],
)