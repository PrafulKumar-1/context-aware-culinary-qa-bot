```markdown
# Context-Aware Culinary QA Bot

## Overview

This project implements a question-answering system designed to provide cooking advice based on a provided recipe text.  The "Context-Aware Culinary QA Bot" ingests a recipe as context and then answers questions posed in natural language related to that recipe.  This allows users to quickly find specific information and guidance within a potentially lengthy recipe.

## How to Run

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd <project_directory>
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the main script:**
    ```bash
    python main.py
    ```
    *Note: You may need to provide the recipe text as input to `main.py`, either through command-line arguments or by modifying the script directly. See `main.py` for specific usage instructions.*

## Example Output

After providing a recipe and posing a question, the system will output an answer extracted from or inferred based on the recipe. For example:

*   **Recipe Input:**  "Preheat oven to 350 degrees. Mix flour, sugar, and baking powder. Add eggs and milk and stir until combined. Bake for 30 minutes."
*   **Question Input:** "What temperature should I preheat the oven to?"
*   **Expected Output:** "350 degrees"

Another example:

*   **Recipe Input:** "Preheat oven to 350 degrees. Mix flour, sugar, and baking powder. Add eggs and milk and stir until combined. Bake for 30 minutes."
*   **Question Input:** "How long should I bake the mixture?"
*   **Expected Output:** "30 minutes"
```