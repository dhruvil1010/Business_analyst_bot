# **Approach Document: The Autonomous Business Analyst**

## **1\. Overall Approach and Technical Choices**

My objective was to build a simple, robust, and autonomous agent system that could effectively research a business concept, synthesize information from multiple sources, and produce a reliable, cited answer.

I chose to implement this system as a linear, multi-stage Python script. This approach prioritizes clarity and reliability, ensuring that each step in the process (searching, extracting, and synthesizing) is completed successfully before the next begins.

### **System Workflow**

The architecture follows a straightforward logical flow:

1. **Researcher Agent (Search):** A function that uses the Google Custom Search API to find a set of relevant articles.  
2. **Extraction Layer:** A utility that scrapes the primary text content from each article URL provided by the researcher.  
3. **Synthesizer Agent (Synthesis):** An AI process that takes the combined text from all sources and uses a single, detailed prompt to generate a cross-verified and cited summary.  
4. **Output Generation:** The final step writes the result and formatted citations to a Markdown file.

### **Key Technical Choices**

* **Language:** Python 3 was chosen for its extensive ecosystem of libraries for web requests, data processing, and AI integration.  
* **Core Libraries:**  
  * requests: For making reliable HTTP requests to the Google Search API.  
  * newspaper3k: A high-level library for article scraping. It was chosen for its ability to quickly extract the core content of a webpage while filtering out boilerplate like ads and navigation bars.  
  * google-generativeai: The official Python SDK for interacting with the Gemini Large Language Model (LLM).

This stack is lightweight, easy to set up, and focuses directly on solving the core problem without unnecessary complexity.

## **2\. Strategy for Finding Reliable Sources**

The "Researcher Agent" is the first and most critical layer of the system. My strategy was to prioritize a structured and reliable method for information retrieval.

* **Tooling:** I implemented this agent using the **Google Custom Search API**.  
* **Rationale:**  
  1. **Quality:** Leveraging Google's powerful search algorithm provides a strong baseline for source quality and relevance.  
  2. **Reliability:** Using an API provides structured, predictable JSON output, which is far more robust than scraping HTML from a search engine results page.  
  3. **Efficiency:** It allows the system to get straight to the content extraction phase without the overhead of navigating search pages or parsing complex result layouts.

The agent is configured to retrieve the top **five** search results for the query, providing a sufficient breadth of sources for effective cross-verification.

## **3\. Choice of Large Language Model (LLM)**

For the "Synthesizer Agent," I used Google's **gemini-2.5-flash model**.

**Reasons for this choice:**

1. **Instruction Following:** The entire synthesis process relies on a single, complex prompt. The gemini-2.5-flash model is highly capable of understanding and following nuanced instructions, such as cross-verifying information and citing sources, within a single request.  
2. **Accessibility (Leveraging the Free Tier):** The Gemini API is accessible via the Google AI Studio, which provides a generous and easy-to-access **free tier**. This includes a high number of free queries per minute (well above the needs of this project) and directly addresses the task's core constraint of **resourcefulness**, as it allows for the development and execution of the agent without requiring a paid subscription or pre-existing credits.  
3. **Large Context Window:** The model has a large context window, which is crucial for this task as it needs to process the combined text of up to five full articles in a single prompt.

## **4\. Synthesizer Agent Logic**

The core of this system is the Synthesizer Agent, which operates on a **single-step synthesis** model. This approach is designed for efficiency and simplicity.

* **Process:**  
  1. **Aggregation:** The text from all successfully scraped articles is aggregated into one large string. Each article's content is clearly demarcated by a unique separator (===Next Article===).  
  2. **Prompt Engineering:** This combined text is embedded into a single, comprehensive prompt. The prompt is carefully engineered to instruct the LLM to perform several tasks simultaneously:  
     * Read and understand the content from all separated articles.  
     * Identify the key points related to the RICE and KANO models.  
     * **Implicitly cross-verify** the information by identifying the most consistent themes across the provided texts.  
     * **Exclude points of conflict** from the final summary to ensure reliability.  
     * Structure the final output as a clear, easy-to-understand summary with bullet points.  
     * Cite the summary with the information it has been given.

This single-prompt method leverages the advanced reasoning capabilities of the modern LLM to perform a complex synthesis task in one efficient call. The quality of the output is heavily dependent on the clarity and detail of the instructions provided in the prompt.

## **5\. Limitations and Future Improvements**

### **Limitations**

1. **Single-Prompt Reliability:** Relying on a single, complex prompt can sometimes be brittle. If the LLM misinterprets one instruction, it can affect the entire output. A multi-step process could offer more granular control and reliability.  
2. **Scraper Fragility:** The `newspaper3k` library is convenient but can fail on websites with heavy JavaScript, complex layouts, or anti-bot measures. The current script does not have a fallback mechanism for failed extractions.  
3. **Source Quality Dependency:** The final output's accuracy is entirely dependent on the quality of the top 5 Google search results. The system implicitly trusts these sources without any independent vetting.  
4. **No Conflict Reporting:** The prompt instructs the model to *exclude* points of conflict, but it doesn't report on *what* those conflicts were. This loses potentially valuable nuance where experts might disagree on a topic.

### **Future Improvements**

1. **Two-Step Synthesis:** The system could be upgraded to a two-step process. The first step would extract structured JSON claims from each article. The second step would then compare these structured claims, providing a much more robust and explicit form of cross-verification and citation.  
2. **Robust Scraping:** Enhance the extraction layer by adding a fallback scraper. If `newspaper3k` fails, the system could try a more low-level library like `BeautifulSoup` to attempt a partial text extraction.  
3. **Command-Line Arguments:** The query is currently hardcoded. The script could be improved by using Python's `argparse` library to allow users to pass in their own search queries from the command line, making the tool more versatile.  
4. **Conflict Resolution and Reporting:** The synthesizer prompt could be modified to not just ignore conflicting points, but to actively highlight them in a separate section of the output, providing the user with a more complete picture of the topic.

## **6\. Setup and Run Instructions**

Follow these steps to set up and run the project.

### **Step 1: Clone the Repository**

```
git clone https://github.com/Aaravthk/business\_analyst\_bot/
cd business\_analyst\_bot
```

### **Step 2: Install Dependencies**

The project requires Python 3\. Install the necessary libraries using pip:

```
pip install google-generativeai newspaper3k requests
```

### **Step 3: Configure Environment Variables**

The system requires API keys for Google Custom Search and the Gemini LLM. You must set these as environment variables.

**Set the following environment variables in your terminal:**

* `CSE_API_KEY`: Your Google Cloud API Key.  
* `SEARCH_ENGINE_ID`: Your Programmable Search Engine ID.  
* `GOOGLE_API_KEY`: Your Gemini API Key (obtained from Google AI Studio).

**On Linux/macOS:**

```
export CSE\_API\_KEY="your\_google\_api\_key\_here"

export SEARCH\_ENGINE\_ID="your\_search\_engine\_id\_here"

export GOOGLE\_API\_KEY="your\_gemini\_api\_key\_here"
```

**On Windows (Command Prompt):**

```
set CSE\_API\_KEY="your\_google\_api\_key\_here"

set SEARCH\_ENGINE\_ID="your\_search\_engine\_id\_here"

set GOOGLE\_API\_KEY="your\_gemini\_api\_key\_here"
```

### **Step 4: Run the Script**

Execute the main Python script from your terminal:

```
python bot.py
```

