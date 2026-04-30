# AT3 - Group Project - Bike shop

**Due:** 21 May by 23:59  
**Points:** 100  
**Submitting:** a file upload  
**File types:** pdf, doc, docx, zip, ipynb, and py  
**Attempts:** 0  
**Allowed attempts:** 2  
**Available:** after 17 Apr at 17:30

### **The Brief:** 
A global bike shop retailer has hired you as their first data scientists. They have been collecting transactional data from their customers for a few years now. 

They are not well versed in Data Science nor Machine Learning. Your team has been tasked to explore existing datasets and propose machine learning use cases that will bring value directly to the business or the end customers.

## **Assignment:**
Each member of your team has to define their own business use case from the shared datasets, train relevant Machine Learning algorithms and showcase results achieved. You have to provide at least one use case for each type of the following data mining problem:

*   Classification analysis (student A - Delisiya)
*   Regression analysis (student B - Vignesh)
*   Anomaly detection (student C - Chris)
*   Clustering analysis (student D - Nella)

So each student has to define a business use case, translate it into a data mining problem and then build Machine Learning solutions accordingly. Group members need to collaborate in order to assign different business use cases, share code and insights.

Here are some examples of potential use cases:
*   Predict the total sales amount for an order or line item (regression)
*   Predict future list prices or costs of products (regression)
*   Estimate the expected monetary value of a customer (regression)
*   Predict whether a customer will place an order in the next period (classification)
*   Classify customers as discount‑sensitive vs non‑sensitive (classification)
*   Classify products into demand bands (classification)
*   Group customers by purchasing behaviour (clustering)
*   Cluster products by sales and pricing characteristics (clustering)
*   Identify similar sales territories (clustering)
*   Detect unusual sales orders or line items (anomaly detection)
*   Identify abnormal price changes or inconsistencies (anomaly detection)
*   Detect unusual customer purchasing behaviour (anomaly detection)

Each student will be assigned 2 tasks: EDA and Model training. Each student will work on their assigned notebooks:

- **Student A** - Delisiya
  - EDA Notebooks:
    - 36106-26AU-AT3-student_id-SA-1-eda-customer.ipynb
    - 36106-26AU-AT3-student_id-SA-2-eda-sales_order_header.ipynb
    - 36106-26AU-AT3-student_id-SA-3-eda-unit_measure.ipynb
  - Model Training Notebooks:
    - 36106-26AU-AT3-student_id-SA-a-Preparation.ipynb
    - 36106-26AU-AT3-student_id-SA-b-Baseline.ipynb
    - 36106-26AU-AT3-student_id-SA-c-classification.ipynb
- **Student B** - Vignesh
  - EDA Notebooks:
    - 36106-26AU-AT3-student_id-SB-1-eda-person.ipynb
    - 36106-26AU-AT3-student_id-SB-2-eda-sales_order_detail.ipynb
  - Model Training Notebooks:
    - 36106-26AU-AT3-student_id-SB-a-Preparation.ipynb
    - 36106-26AU-AT3-student_id-SB-b-Baseline.ipynb
    - 36106-26AU-AT3-student_id-SB-c-regression.ipynb
- **Student C** - Chris
  - EDA Notebooks:
    - 36106-26AU-AT3-student_id-SC-1-eda-store.ipynb
    - 36106-26AU-AT3-student_id-SC-2-eda-product.ipynb
    - 36106-26AU-AT3-student_id-SC-3-eda-product_sub_category.ipynb
    - 36106-26AU-AT3-student_id-SC-4-eda-product_category.ipynb
  - Model Training Notebooks:
    - 36106-26AU-AT3-student_id-SC-a-Preparation.ipynb
    - 36106-26AU-AT3-student_id-SC-b-Baseline.ipynb
    - 36106-26AU-AT3-student_id-SC-c-anomaly.ipynb
- **Student D** - Nella
  - EDA Notebooks:
    - 36106-26AU-AT3-student_id-SD-1-eda-sales_territory.ipynb
    - 36106-26AU-AT3-student_id-SD-2-eda-special_offer.ipynb
    - 36106-26AU-AT3-student_id-SD-3-eda-special_offer_product.ipynb
    - 36106-26AU-AT3-student_id-SD-4-eda-product_cost_history.ipynb
    - 36106-26AU-AT3-student_id-SD-5-eda-product_list_price_history.ipynb
  - Model Training Notebooks:
    - 36106-26AU-AT3-student_id-SD-a-Preparation.ipynb
    - 36106-26AU-AT3-student_id-SD-b-Baseline.ipynb
    - 36106-26AU-AT3-student_id-SD-c-clustering.ipynb

**Notes:** Each student can use more than the EDA datasets assigned to them for model training and data preparation. For example, student A can decide to use customers, product and sales_territory for their use case, and prepare the dataset for training their regression models.

Some code has already been implemented in the notebooks. You should not modify them and should use the defined variables.

The model training notebook will contain the final Python code for each student. After running all the required experiments, each student will wrap their best approach in a single clean notebook. 

**Note:** You need to save all datasets in the sub-folder from where your notebooks are: `36106/assignment/AT3/data`

*[Image: Screenshot 2026-04-05 at 3.35.52 pm.png]*

You will write a final report presenting the business use cases for each students, assessing the benefits and drawbacks of each model predictions, the dataset used for training, the approaches you took during your experimentation phase, best results achieved, analysis on correct and incorrect predictions, business impacts and ethical consideration of your model and final recommendation. The report should not exceed 10000 words. You will use the following project report template: 

`36106-26AU-AT3-group_id-project_report.docx`

### **Submission Requirements:** 
You will need to submit the following files on Canvas:
*   All students Jupyter notebooks as **.ipynb** files
*   All students Jupyter notebooks as **.pdf** files (they need to be editable i.e we can copy-paste their content). 
*   1 final report and submit it on Canvas as **.docx** (or **.doc**) file (.pdf is **NOT ALLOWED**)
*   1 .zip file containing all your files (naming convention: `36106-25SP-AT3-group_id-artefacts.zip`)

One student will submit all files (notebooks and report) on behalf of the group.

All assignments need to be submitted before the due date on Canvas. Penalties will be applied for late submission.

Note: Upon uploading your files, you must agree to the End-User License Agreement and check the box stating "This assignment submission is my own, original work".

### **Dataset:**
*   customer
*   person
*   product_category
*   product_cost_history
*   product_list_price_history
*   product_sub_category
*   product
*   sales_order_detail
*   sales_order_header
*   sales_territory
*   special_offer_product
*   special_offer
*   store
*   unit_measure

## **Rubric: 36106-AT3**

**Total points: 100**

1. **Quality, relevance and cleanliness of code and visualisation** *(Marked individually)* — 20 pts
    * **HD (20 to >17.0 Pts):**
        * 🏆 Completed between 90-100% of the requirements
        * 🏆 Code is efficient, easy to understand, and maintain
        * 🏆 Clearly and effectively documented code
        * 🏆 Code executes without errors
    * **D (17 to >15.0 Pts):**
        * ✅ Completed between 80-90% of the requirements
        * ✅ The code is fairly efficient without sacrificing readability and understanding
        * ✅ Clearly documented code
        * ✅ Code executes without errors
    * **C (15 to >13.0 Pts):**
        * 🆗 Completed between 65-80% of the requirements
        * 🆗 A logical solution that is relatively easy to follow but it is not the most efficient
        * 🆗 Basic code documentation has been completed
        * 🆗 Code executes with minor errors
    * **P (13 to >10.0 Pts):**
        * ⚠️ Completed between 50-65% of the requirements
        * ⚠️ A difficult to understand and inefficient solution
        * ⚠️ Very limited code documentation included
        * ⚠️ Code executes with non-critical errors
    * **F (10 to >0 Pts):**
        * ❌ Completed less than 50% of the requirements
        * ❌ Solution is not relevant or missing
        * ❌ No code documentation included
        * ❌ Code executes with critical errors

2. **Breadth of evidence of collaborative work (e.g. meeting minutes, details of contributions etc)** *(Marked individually)* — 10 pts
    * **HD (10 to >8.0 Pts):**
        * 🏆 Led the group while doing their part
        * 🏆 Participated in all group meetings
        * 🏆 Helps direct group in assigning tasks and meeting goals
        * 🏆 Almost always listens to, shares with, and supports the efforts of others. Tries to keep people working well together
    * **D (8 to >7.0 Pts):**
        * ✅ Did more than the required work
        * ✅ Participated in most group meetings
        * ✅ Participates in assigning tasks and setting goals.
        * ✅ Usually listens to, shares with and supports the efforts of others. Does not cause "waves" in the group
    * **C (7 to >6.0 Pts):**
        * 🆗 Did their part of the required work
        * 🆗 Participated in some group meetings
        * 🆗 Participates marginally in assigning tasks and setting goals.
        * 🆗 Often listens to shares with, and supports the efforts of others.
    * **P (6 to >5.0 Pts):**
        * ⚠️ Could have done more of the required work
        * ⚠️ Participated in few group meetings
        * ⚠️ Watches but doesn't participate in assigning tasks and setting goals.
        * ⚠️ Rarely listens to, shares with, and supports the efforts of others.
    * **F (5 to >0 Pts):**
        * ❌ Did not do any of the expected work
        * ❌ Not participated in any group meetings
        * ❌ Didn't participate to task assignment and goal settings
        * ❌ Had difficulty working with others

3. **Depth of discussion of ethics/privacy issues (including matters related to Indigenous people), value, benefits, risks and recommendation for business stakeholders and final users** *(Marked per group)* — 15 pts
    * **HD (15 to >12.0 Pts):**
        * 🏆 Critical affected parties (both direct and indirect) are identified
        * 🏆 Solution and ethical analysis is logical and clearly presented at a level that reflects extensive reflection and insight.
        * 🏆 Key recommendations to achieve business objectives with strong justifications and proper references. Good relevance between your analysis and the organisational strategies
    * **D (12 to >11.0 Pts):**
        * ✅ Critical directly affected parties are identified
        * ✅ Solution and ethical analysis is logical and clearly presented.
        * ✅ Key recommendations to achieve business objectives with clear justifications and references
    * **C (11 to >9.0 Pts):**
        * 🆗 Most critical affected parties (both direct and indirect) are identified.
        * 🆗 Solution and ethical analysis is logical and clear. The analysis may be superficial at some level.
        * 🆗 Good attempt in making business recommendations, though the justifications may be a bit weak
    * **P (9 to >7.0 Pts):**
        * ⚠️ Most critical directly affected parties are identified.
        * ⚠️ Solution and ethical analysis is too generic and not specific enough
        * ⚠️ Attempt in making business recommendations, though the justifications are vague or not relevant
    * **F (7 to >0 Pts):**
        * ❌ Affected parties are not identified completely. Major players critical to analysis are not identified.
        * ❌ Analysis was not carried out sufficiently and is fundamentally flawed. Solution may be trivial or illogical.
        * ❌ Limited or vague business recommendations on the topics

4. **Soundness of justification for selected techniques for a given business problem and objectives** *(Marked individually)* — 20 pts
    * **HD (20 to >17.0 Pts):**
        * 🏆 Excellent problem/opportunity statement. Clear, realistic and easy-to-understand set of well-consistent project goals.
        * 🏆 Thorough description of data analysis that demonstrates good understanding of sources of error and reproducibility
        * 🏆 Description of data preparation methods/approaches is clear, accurate, detailed enough and demonstrates good understanding of ML theory and/or practice
        * 🏆 The ML approach, relevance and justification are clearly formulated and well-substantiated using academic or external literature
        * 🏆 Describe the performance of the models with proper analysis and explanation for any variations in performance
    * **D (17 to >15.0 Pts):**
        * ✅ Good problem/opportunity statement. Clear and reasonable set of project goals, with good consistency
        * ✅ Substantial description of data analysis that demonstrates exploratory analysis
        * ✅ Description of data preparation methods/approaches is clear, accurate, and detailed enough to reproduce the work
        * ✅ The ML approach, relevance and justification are well-connected using some grounding in academic or external literature
        * ✅ Describe the performance of the models with reasonable analysis and explanation for any variations in performance
    * **C (15 to >13.0 Pts):**
        * 🆗 Include problem/opportunity statement. Reasonable set of consistent project goals
        * 🆗 Adequate description of data analysis that demonstrates some exploratory analysis
        * 🆗 Description of data preparation methods/approaches is clear but some details are missing for reproducibility of work
        * 🆗 The ML approach, relevance and justification are broadly described. Limited academic or external literature used to substantiate arguments.
        * 🆗 Describe the performance of the models with partial analysis, but the explanation for any variations in performance may be clearer
    * **P (13 to >10.0 Pts):**
        * ⚠️ Shows reasonable attempt to a problem/opportunity statement, Small, incomplete and set of goals with poor consistency
        * ⚠️ Partial description of data analysis
        * ⚠️ Not detailed and/or accurate depiction of data preparation methods
        * ⚠️ The ML approach, relevance and justification are unclear. Limited academic or external literature used to substantiate arguments.
        * ⚠️ Describe the performance of the models with some analysis, but the explanation for any variations in performance may be insufficient
    * **F (10 to >0 Pts):**
        * ❌ No attempt to state problem/opportunity or not relevant
        * ❌ Missing description of data analysis
        * ❌ Demonstrates no clear focus or development of data preparation methods
        * ❌ Missing elements of the ML approach, relevance and justification
        * ❌ No description or inadequate description of the performance of the models and the explanation for any variations in performance may be absent or inadequate.

5. **Clarity and accuracy of results achieved and supporting evidence provided** *(Marked individually)* — 20 pts
    * **HD (20 to >17.0 Pts):**
        * 🏆 Business problem is narrowly focused and suggests how the answer will be investigated
        * 🏆 Hypotheses are testable and accurately stated in acceptable format
        * 🏆 Data analysis shows excellent understanding and identification of data anomalies and main characteristics of the data
        * 🏆 Uses correct and complete quantitative and/or qualitative analysis to make relevant and correct decisions
        * 🏆 Many aspects of evaluation are discussed and a clear conclusion is drawn, with direct reference to the purpose of the experiment
    * **D (17 to >15.0 Pts):**
        * ✅ Business problem is answerable but not narrowly focused
        * ✅ Hypotheses are testable and clearly stated in acceptable format
        * ✅ Data analysis shows a good understanding and identification of main data anomalies and main characteristics of the data
        * ✅ Quantitative and/or qualitative analysis is given to support a relevant decision, but it is either only partially correct or partially complete
        * ✅ A clear conclusion is drawn from the work reported and a defended proposal for further investigation is proposed, with clear links to both the work reported and the domain of application.
    * **C (15 to >13.0 Pts):**
        * 🆗 Business problem is too broad and not narrowly focused
        * 🆗 Hypotheses are too broad and not easily testable
        * 🆗 Data analysis shows some understanding and identification of data anomalies and characteristics of the data
        * 🆗 Reasonable decision is made but quantitative and/or qualitative analysis is lacking details
        * 🆗 A rounded, balanced summary of the work is presented with a justified proposal given
    * **P (13 to >10.0 Pts):**
        * ⚠️ Business problem is vague, and not narrowly focused complete; minor errors/omissions
        * ⚠️ Hypotheses are generic and not specific
        * ⚠️ Data analysis shows limited understanding and identification of data some anomalies and some characteristics of the data
        * ⚠️ An incorrect quantitative and/or qualitative analysis or major error is given to support a decision.
        * ⚠️ A summary of the work is presented and a proposal made
    * **F (10 to >0 Pts):**
        * ❌ Business problem is not relevant and not practically investigated
        * ❌ Hypothesis is poorly stated, missing or not relevant
        * ❌ No attempt to perform data analysis or not relevant
        * ❌ Either no reasonable decision is made or, if present, is not based on quantitative and/or qualitative analysis
        * ❌ Answer does not demonstrate adequate engagement with the problem nor a qualitative understanding of the work reported

6. **Clarity and quality of written report, data visualisation and appropriateness of communication style to audience** *(Marked individually)* — 15 pts
    * **HD (15 to >12.0 Pts):**
        * 🏆 Report is well-written and presented professionally, appropriate use of formality items, professional use of references
        * 🏆 Information and ideas are presented in a logical sequence which flows naturally and is engaging to the audience
        * 🏆 Accurate observation table, data table, and graph are present. The data graph is properly set up and is supported by the data in the chart
        * 🏆 Interpretation of data displays contains all critical elements and relevant details, and contains no irrelevant data
    * **D (12 to >11.0 Pts):**
        * ✅ Well-written report that could be more concise or less error-prone
        * ✅ Information and ideas are presented in a logical sequence which is followed by the reader with little or no difficulty
        * ✅ Observation table or data table needs to be properly labeled to make sense of the data and /or graph needs to be properly labeled to make better sense of the results
        * ✅ Interpretation of data displays contains some critical elements and some relevant details, and additional irrelevant information may be included
    * **C (11 to >9.0 Pts):**
        * 🆗 Most aspects are covered with good efforts, though minor mistakes or typos may exist
        * 🆗 Information and ideas are presented in an order that the audience can follow with minimum difficulty
        * 🆗 Data missing from the observation table, data table, and or graph
        * 🆗 Interpretation of data displays contains few critical elements and few relevant details
    * **P (9 to >7.0 Pts):**
        * ⚠️ Reasonably-written report with grammar, mechanics, or structural issues
        * ⚠️ Information and ideas are presented in an order that the audience can follow with minimum difficulty but lacks relevance or details
        * ⚠️ Includes appropriate but not accurate displays of the data
        * ⚠️ Interpretation of data displays contains few critical elements and few relevant details, and includes irrelevant information
    * **F (7 to >0 Pts):**
        * ❌ Poorly presented, many typos, missing key sections, poor use of formality items, badly structured report
        * ❌ Information and ideas are poorly sequenced (the author jumps around). The audience has difficulty following the thread of thought
        * ❌ Does not include appropriate displays of the data
        * ❌ Interpretation of data is absent or blatantly incorrect