import random

QUESTION_BANK = {

    "AI": [

{
    "question":"What is Artificial Intelligence?",
    "answer":"Artificial Intelligence is the simulation of human intelligence by machines to perform learning, reasoning and decision making.",
    "keywords":["artificial intelligence","AI","learning","reasoning","decision making"]
},

{
    "question":"What is Machine Learning?",
    "answer":"Machine Learning is a branch of Artificial Intelligence that enables computers to learn from data without explicit programming.",
    "keywords":["machine learning","AI","data","algorithm","learning"]
},

{
    "question":"What is Deep Learning?",
    "answer":"Deep Learning is a subset of Machine Learning that uses artificial neural networks with multiple layers.",
    "keywords":["deep learning","neural network","layers","machine learning"]
},

{
    "question":"What is Natural Language Processing?",
    "answer":"Natural Language Processing enables computers to understand, process and generate human language.",
    "keywords":["NLP","natural language","text","speech","language"]
},

{
    "question":"What is Computer Vision?",
    "answer":"Computer Vision enables computers to understand and analyze images and videos.",
    "keywords":["computer vision","image","video","object detection","recognition"]
},

{
    "question":"What is supervised learning?",
    "answer":"Supervised learning uses labeled data to train models for prediction and classification.",
    "keywords":["supervised","labeled data","classification","prediction"]
},

{
    "question":"What is unsupervised learning?",
    "answer":"Unsupervised learning finds patterns and relationships in unlabeled data.",
    "keywords":["unsupervised","unlabeled","clustering","patterns"]
},

{
    "question":"What is reinforcement learning?",
    "answer":"Reinforcement learning trains an agent using rewards and penalties to make decisions.",
    "keywords":["reinforcement","agent","reward","penalty","environment"]
},

{
    "question":"What is a neural network?",
    "answer":"A neural network is a computing model inspired by the human brain consisting of interconnected neurons.",
    "keywords":["neural network","neurons","brain","layers"]
},
{
    "question":"What are the applications of Artificial Intelligence?",
    "answer":"AI is used in healthcare, finance, education, robotics, self driving cars, recommendation systems and virtual assistants.",
    "keywords":["healthcare","finance","robotics","education","virtual assistant","recommendation"]
},
{
    "question":"What is an AI model?",
    "answer":"An AI model is a trained program that makes predictions or decisions using data.",
    "keywords":["AI model","trained","prediction","decision","data"]
},

{
    "question":"What is training data?",
    "answer":"Training data is the dataset used to train a machine learning model.",
    "keywords":["training data","dataset","learning","model"]
},

{
    "question":"What is testing data?",
    "answer":"Testing data is used to evaluate the performance of a trained model.",
    "keywords":["testing data","evaluation","performance","model"]
},

{
    "question":"What is overfitting?",
    "answer":"Overfitting occurs when a model learns the training data too well and performs poorly on new data.",
    "keywords":["overfitting","training","poor performance","new data"]
},

{
    "question":"What is underfitting?",
    "answer":"Underfitting occurs when a model is too simple to learn the patterns in the data.",
    "keywords":["underfitting","simple model","patterns","data"]
},

{
    "question":"What is a dataset?",
    "answer":"A dataset is a collection of data used for training and testing machine learning models.",
    "keywords":["dataset","data","training","testing"]
},

{
    "question":"What is data preprocessing?",
    "answer":"Data preprocessing involves cleaning, transforming and preparing data before model training.",
    "keywords":["preprocessing","cleaning","transformation","data"]
},

{
    "question":"What is feature engineering?",
    "answer":"Feature engineering is the process of selecting and creating useful features for machine learning models.",
    "keywords":["feature engineering","features","selection","machine learning"]
},

{
    "question":"What is classification in Machine Learning?",
    "answer":"Classification predicts the category or class of an input using labeled data.",
    "keywords":["classification","category","class","prediction","labeled data"]
},

{
    "question":"What is regression in Machine Learning?",
    "answer":"Regression predicts continuous numerical values based on input data.",
    "keywords":["regression","continuous","prediction","numerical values"]
},

],

"Web Development": [

{
"question":"What is HTML?",
"answer":"HTML stands for HyperText Markup Language and is used to create the structure of web pages.",
"keywords":["html","hypertext","markup","web page"]
},

{
"question":"What is CSS?",
"answer":"CSS stands for Cascading Style Sheets and is used to style web pages.",
"keywords":["css","style","design","layout"]
},

{
"question":"What is JavaScript?",
"answer":"JavaScript is a scripting language used to make web pages interactive.",
"keywords":["javascript","interactive","scripting","web"]
},

{
"question":"What is Flask?",
"answer":"Flask is a lightweight Python web framework used for web application development.",
"keywords":["flask","python","framework","web"]
},

{
"question":"What is the difference between GET and POST methods?",
"answer":"GET retrieves data while POST sends data securely to the server.",
"keywords":["get","post","request","server"]
},

{
"question":"What is a URL?",
"answer":"A URL is the address of a resource on the internet.",
"keywords":["url","web address","internet"]
},

{
"question":"What is HTTP?",
"answer":"HTTP is the HyperText Transfer Protocol used for communication between client and server.",
"keywords":["http","protocol","client","server"]
},

{
"question":"What is HTTPS?",
"answer":"HTTPS is the secure version of HTTP that uses SSL/TLS encryption.",
"keywords":["https","ssl","tls","secure"]
},

{
"question":"What is Bootstrap?",
"answer":"Bootstrap is a CSS framework used to build responsive websites quickly.",
"keywords":["bootstrap","css","responsive","framework"]
},

{
"question":"What is Responsive Web Design?",
"answer":"Responsive Web Design makes websites adapt to different screen sizes.",
"keywords":["responsive","mobile","screen","layout"]
},

{
"question":"What is a database?",
"answer":"A database stores and manages data in an organized manner.",
"keywords":["database","data","storage"]
},

{
"question":"What is SQL?",
"answer":"SQL is the Structured Query Language used to manage relational databases.",
"keywords":["sql","database","query"]
},

{
"question":"What is SQLite?",
"answer":"SQLite is a lightweight relational database used in many Python applications.",
"keywords":["sqlite","database","python"]
},

{
"question":"What is a primary key?",
"answer":"A primary key uniquely identifies each record in a table.",
"keywords":["primary key","unique","record"]
},

{
"question":"What is a foreign key?",
"answer":"A foreign key links two database tables together.",
"keywords":["foreign key","relationship","table"]
},

{
"question":"What is an API?",
"answer":"An API allows different software applications to communicate with each other.",
"keywords":["api","communication","software"]
},

{
"question":"What is Jinja?",
"answer":"Jinja is the template engine used by Flask to create dynamic HTML pages.",
"keywords":["jinja","template","flask"]
},

{
"question":"What is a session in Flask?",
"answer":"A session stores user-specific information across multiple requests.",
"keywords":["session","flask","user","login"]
},

{
"question":"What is authentication?",
"answer":"Authentication verifies the identity of a user before granting access.",
"keywords":["authentication","login","identity"]
},

{
"question":"Explain your web development project.",
"answer":"Describe the project, technologies used, your role and its main features.",
"keywords":["project","html","css","flask","database"]
}

],
"Data Science": [

{
"question":"What is Data Science?",
"answer":"Data Science is the process of extracting useful insights from data using statistics, programming and machine learning.",
"keywords":["data science","statistics","machine learning","data","insights"]
},

{
"question":"What is Big Data?",
"answer":"Big Data refers to very large datasets that cannot be processed using traditional methods.",
"keywords":["big data","large data","processing"]
},

{
"question":"What is Data Analysis?",
"answer":"Data analysis is the process of examining data to discover useful information and support decision making.",
"keywords":["data analysis","information","decision making"]
},

{
"question":"What is Data Visualization?",
"answer":"Data visualization is the graphical representation of data using charts and graphs.",
"keywords":["visualization","graphs","charts"]
},

{
"question":"What is Pandas?",
"answer":"Pandas is a Python library used for data manipulation and analysis.",
"keywords":["pandas","python","dataframe","analysis"]
},

{
"question":"What is NumPy?",
"answer":"NumPy is a Python library used for numerical computing and array operations.",
"keywords":["numpy","array","python","numerical"]
},

{
"question":"What is Matplotlib?",
"answer":"Matplotlib is a Python library used for creating graphs and charts.",
"keywords":["matplotlib","graphs","charts","python"]
},

{
"question":"What is a DataFrame?",
"answer":"A DataFrame is a two-dimensional table provided by Pandas.",
"keywords":["dataframe","pandas","table"]
},

{
"question":"What is data cleaning?",
"answer":"Data cleaning removes incorrect, duplicate and missing values from data.",
"keywords":["data cleaning","missing values","duplicates"]
},

{
"question":"What is missing data?",
"answer":"Missing data refers to unavailable values in a dataset.",
"keywords":["missing data","dataset","null"]
},

{
"question":"What is exploratory data analysis?",
"answer":"Exploratory Data Analysis is the process of understanding data using statistics and visualization.",
"keywords":["EDA","exploration","statistics","visualization"]
},

{
"question":"What is data preprocessing?",
"answer":"Data preprocessing prepares raw data before analysis or machine learning.",
"keywords":["preprocessing","cleaning","transformation"]
},

{
"question":"What is feature selection?",
"answer":"Feature selection identifies the most important variables for model building.",
"keywords":["feature selection","variables","model"]
},

{
"question":"What is correlation?",
"answer":"Correlation measures the relationship between two variables.",
"keywords":["correlation","relationship","variables"]
},

{
"question":"What is normalization?",
"answer":"Normalization scales numerical values into a common range.",
"keywords":["normalization","scaling","data"]
},

{
"question":"What is standardization?",
"answer":"Standardization transforms data to have zero mean and unit variance.",
"keywords":["standardization","mean","variance"]
},

{
"question":"What is CSV?",
"answer":"CSV stands for Comma Separated Values and is used to store tabular data.",
"keywords":["csv","comma separated","table"]
},

{
"question":"What is SQL in Data Science?",
"answer":"SQL is used to retrieve, manage and analyze data stored in databases.",
"keywords":["sql","database","query"]
},

{
"question":"Why is Python popular in Data Science?",
"answer":"Python provides powerful libraries like Pandas, NumPy and Scikit-learn for data analysis and machine learning.",
"keywords":["python","pandas","numpy","scikit-learn"]
},

{
"question":"Explain a Data Science project you have worked on.",
"answer":"Describe the problem, dataset, tools, methods, results and your contribution.",
"keywords":["project","dataset","analysis","python"]
}

],
"ML": [

{
"question":"What is Machine Learning?",
"answer":"Machine Learning is a branch of Artificial Intelligence that enables computers to learn from data without explicit programming.",
"keywords":["machine learning","AI","data","learning","algorithm"]
},

{
"question":"What are the types of Machine Learning?",
"answer":"The main types are supervised learning, unsupervised learning and reinforcement learning.",
"keywords":["supervised","unsupervised","reinforcement"]
},

{
"question":"What is supervised learning?",
"answer":"Supervised learning uses labeled data to train prediction models.",
"keywords":["supervised","labeled","prediction"]
},

{
"question":"What is unsupervised learning?",
"answer":"Unsupervised learning discovers patterns in unlabeled data.",
"keywords":["unsupervised","patterns","clustering"]
},

{
"question":"What is reinforcement learning?",
"answer":"Reinforcement learning trains an agent using rewards and penalties.",
"keywords":["reinforcement","agent","reward","penalty"]
},

{
"question":"What is a dataset?",
"answer":"A dataset is a collection of data used for training and testing machine learning models.",
"keywords":["dataset","training","testing"]
},

{
"question":"What is model training?",
"answer":"Model training is the process of teaching a machine learning algorithm using data.",
"keywords":["training","model","algorithm"]
},

{
"question":"What is model testing?",
"answer":"Model testing evaluates the performance of a trained model using unseen data.",
"keywords":["testing","evaluation","performance"]
},

{
"question":"What is overfitting?",
"answer":"Overfitting occurs when a model performs well on training data but poorly on new data.",
"keywords":["overfitting","training","new data"]
},

{
"question":"What is underfitting?",
"answer":"Underfitting occurs when a model fails to learn the patterns in data.",
"keywords":["underfitting","patterns","data"]
},

{
"question":"What is a feature?",
"answer":"A feature is an input variable used to train a machine learning model.",
"keywords":["feature","input","variable"]
},

{
"question":"What is a label?",
"answer":"A label is the correct output used in supervised learning.",
"keywords":["label","output","supervised"]
},

{
"question":"What is classification?",
"answer":"Classification predicts categories or classes.",
"keywords":["classification","category","prediction"]
},

{
"question":"What is regression?",
"answer":"Regression predicts continuous numerical values.",
"keywords":["regression","continuous","prediction"]
},

{
"question":"What is clustering?",
"answer":"Clustering groups similar data points together.",
"keywords":["clustering","groups","similar"]
},

{
"question":"What is K-Means?",
"answer":"K-Means is an unsupervised clustering algorithm.",
"keywords":["kmeans","clustering","unsupervised"]
},

{
"question":"What is Decision Tree?",
"answer":"A Decision Tree is a supervised learning algorithm used for classification and regression.",
"keywords":["decision tree","classification","regression"]
},

{
"question":"What is Random Forest?",
"answer":"Random Forest combines multiple decision trees to improve prediction accuracy.",
"keywords":["random forest","decision tree","accuracy"]
},

{
"question":"What is Scikit-learn?",
"answer":"Scikit-learn is a Python library for machine learning.",
"keywords":["scikit-learn","python","machine learning"]
},

{
"question":"Explain a Machine Learning project.",
"answer":"Describe the problem, dataset, algorithm, training process and results.",
"keywords":["project","dataset","algorithm","training"]
}

],
"Cyber Security": [

{
"question":"What is Cyber Security?",
"answer":"Cyber Security is the practice of protecting computers, networks and data from cyber attacks.",
"keywords":["cyber security","protection","network","data","attack"]
},

{
"question":"What is a cyber attack?",
"answer":"A cyber attack is an attempt to damage, steal or gain unauthorized access to computer systems.",
"keywords":["cyber attack","unauthorized","access","damage"]
},

{
"question":"What is malware?",
"answer":"Malware is malicious software designed to harm or exploit computer systems.",
"keywords":["malware","virus","software","harm"]
},

{
"question":"What is a virus?",
"answer":"A computer virus is a malicious program that spreads by infecting files and systems.",
"keywords":["virus","malicious","infect","files"]
},

{
"question":"What is phishing?",
"answer":"Phishing is a cyber attack that tricks users into revealing sensitive information through fake emails or websites.",
"keywords":["phishing","email","fake","password"]
},

{
"question":"What is ransomware?",
"answer":"Ransomware is malware that encrypts files and demands payment to restore access.",
"keywords":["ransomware","encrypt","payment","files"]
},

{
"question":"What is a firewall?",
"answer":"A firewall monitors and controls incoming and outgoing network traffic.",
"keywords":["firewall","network","traffic","security"]
},

{
"question":"What is encryption?",
"answer":"Encryption converts readable data into an unreadable format to protect information.",
"keywords":["encryption","secure","data","cipher"]
},

{
"question":"What is decryption?",
"answer":"Decryption converts encrypted data back into readable information.",
"keywords":["decryption","encrypted","readable"]
},

{
"question":"What is authentication?",
"answer":"Authentication verifies the identity of a user before allowing access.",
"keywords":["authentication","identity","login"]
},

{
"question":"What is authorization?",
"answer":"Authorization determines what resources an authenticated user can access.",
"keywords":["authorization","permissions","access"]
},

{
"question":"What is a password policy?",
"answer":"A password policy defines rules for creating strong and secure passwords.",
"keywords":["password","policy","strong","security"]
},

{
"question":"What is two-factor authentication?",
"answer":"Two-factor authentication requires two methods of verification before granting access.",
"keywords":["2FA","two factor","verification"]
},

{
"question":"What is SQL Injection?",
"answer":"SQL Injection is an attack that inserts malicious SQL queries into applications.",
"keywords":["sql injection","database","attack","sql"]
},

{
"question":"What is Cross Site Scripting (XSS)?",
"answer":"Cross Site Scripting injects malicious scripts into trusted websites.",
"keywords":["xss","script","browser","website"]
},

{
"question":"What is a VPN?",
"answer":"A VPN creates a secure encrypted connection over the internet.",
"keywords":["vpn","encrypted","connection","internet"]
},

{
"question":"What is social engineering?",
"answer":"Social engineering manipulates people into revealing confidential information.",
"keywords":["social engineering","human","confidential","information"]
},

{
"question":"What is a data breach?",
"answer":"A data breach is unauthorized access to confidential or sensitive information.",
"keywords":["data breach","unauthorized","data","security"]
},

{
"question":"Why are software updates important?",
"answer":"Software updates fix bugs and security vulnerabilities.",
"keywords":["updates","security","bugs","patch"]
},

{
"question":"Explain a Cyber Security project.",
"answer":"Describe the objective, tools used, implementation and security outcome.",
"keywords":["project","security","implementation","tools"]
}

],
"Cloud Computing": [

{
"question":"What is Cloud Computing?",
"answer":"Cloud Computing is the delivery of computing services such as servers, storage and software over the internet.",
"keywords":["cloud computing","internet","servers","storage","services"]
},

{
"question":"What are the types of cloud deployment models?",
"answer":"The main deployment models are Public Cloud, Private Cloud and Hybrid Cloud.",
"keywords":["public cloud","private cloud","hybrid cloud"]
},

{
"question":"What are the service models in cloud computing?",
"answer":"The main service models are IaaS, PaaS and SaaS.",
"keywords":["iaas","paas","saas"]
},

{
"question":"What is IaaS?",
"answer":"Infrastructure as a Service provides virtual servers, storage and networking resources.",
"keywords":["iaas","infrastructure","virtual machines","storage"]
},

{
"question":"What is PaaS?",
"answer":"Platform as a Service provides a platform for developing and deploying applications.",
"keywords":["paas","platform","development","deployment"]
},

{
"question":"What is SaaS?",
"answer":"Software as a Service delivers software applications over the internet.",
"keywords":["saas","software","internet","application"]
},

{
"question":"What are the advantages of Cloud Computing?",
"answer":"Cloud Computing provides scalability, flexibility, cost savings and easy accessibility.",
"keywords":["scalability","flexibility","cost","accessibility"]
},

{
"question":"What is cloud storage?",
"answer":"Cloud storage allows users to store and access data over the internet.",
"keywords":["cloud storage","data","internet"]
},

{
"question":"What is virtualization?",
"answer":"Virtualization creates virtual versions of physical computing resources.",
"keywords":["virtualization","virtual machine","resources"]
},

{
"question":"What is a virtual machine?",
"answer":"A virtual machine is a software-based computer that runs like a physical computer.",
"keywords":["virtual machine","vm","software"]
},

{
"question":"What is AWS?",
"answer":"AWS is Amazon Web Services, a leading cloud computing platform.",
"keywords":["aws","amazon","cloud"]
},

{
"question":"What is Microsoft Azure?",
"answer":"Microsoft Azure is a cloud computing platform provided by Microsoft.",
"keywords":["azure","microsoft","cloud"]
},

{
"question":"What is Google Cloud Platform?",
"answer":"Google Cloud Platform provides cloud computing services by Google.",
"keywords":["gcp","google cloud","cloud"]
},

{
"question":"What is load balancing?",
"answer":"Load balancing distributes network traffic across multiple servers.",
"keywords":["load balancing","servers","traffic"]
},

{
"question":"What is scalability?",
"answer":"Scalability is the ability of a system to handle increasing workloads.",
"keywords":["scalability","performance","resources"]
},

{
"question":"What is elasticity?",
"answer":"Elasticity is the ability to automatically increase or decrease resources based on demand.",
"keywords":["elasticity","resources","demand"]
},

{
"question":"What is cloud security?",
"answer":"Cloud security protects cloud systems, applications and data from threats.",
"keywords":["cloud security","data","protection"]
},

{
"question":"What is a data center?",
"answer":"A data center is a facility that houses servers and networking equipment.",
"keywords":["data center","servers","network"]
},

{
"question":"What is backup in cloud computing?",
"answer":"Cloud backup stores copies of data to recover it in case of failure or loss.",
"keywords":["backup","recovery","data"]
},

{
"question":"Explain a Cloud Computing project.",
"answer":"Describe the objective, cloud platform used, implementation and results.",
"keywords":["project","cloud","implementation","platform"]
}
],
}

def get_questions(domain):
    if domain not in QUESTION_BANK:
        return []

    questions = QUESTION_BANK[domain]

    return random.sample(
        questions,
        min(10, len(questions))
    )
