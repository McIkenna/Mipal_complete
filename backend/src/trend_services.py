from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.ml.clustering import LDA
from pyspark.sql.session import SparkSession
import pandas as pd
# import pyodbc
from pyspark.ml.feature import CountVectorizer, RegexTokenizer, StopWordsRemover
# from nltk.tokenize import RegexpTokenizer
from pyspark.sql.functions import col, udf
# from nltk.corpus import stopwords
from services import get_all_customer_searches, get_all_buyer_reviews

spark = SparkSession.builder.appName("tokenized").getOrCreate()

def tokenize_sentences(indexed_table_df):
    """
    Tokenizes sentences in a CSV file and performs LDA topic modeling.
    """
    #Replace null values with "missing" in the content column
    indexed_table_df = indexed_table_df.na.fill("missing", "content")
    # indexed_table_df.show()


    #tokenizer = Tokenizer(inputCol="content", outputCol="tokens")

    regexTokenizer = RegexTokenizer(inputCol="content", outputCol="tokens", minTokenLength=4, pattern="\\W")
    # alternatively, pattern="\\w+", gaps(False)

    countTokens = udf(lambda tokens: len(tokens), IntegerType())
    tokenized = regexTokenizer.transform(indexed_table_df)
    # tokenized.select("tokens").show(truncate=False)
    return tokenized
   
def lda_model_service(tokenized):

    stopWordsRemover = StopWordsRemover(inputCol="tokens", outputCol="filtered")

    filteredWords = stopWordsRemover.transform(tokenized)
    # filteredWords.select("filtered").show(truncate=False)

    vectorizer = CountVectorizer() \
    .setInputCol("filtered") \
    .setOutputCol("features") \
    .setVocabSize(10000) \
    .setMinDF(5) \
    .fit(filteredWords) 
    
    countVectors = vectorizer.transform(filteredWords).select("index", "features")
    # countVectors.show(truncate=False)

    # lda_countVector = map((lambda index, countVector: (index, countVector)), countVectors)

    lda_model = LDA(optimizer="online", k=10, maxIter=3)
    model2 = lda_model.fit(countVectors)
    # model2.describeTopics().show()

    lda = LDA(
    featuresCol='features',
    optimizer='em',
    maxIter=3,
    k=10
    )

    lda_model = lda.fit(countVectors)
    # lda_model.describeTopics().show()
    topicIndices = model2.describeTopics(maxTermsPerTopic = 5)
    vocabList = vectorizer.vocabulary


    vocab_broadcast = spark.sparkContext.broadcast(vocabList)
    topics = model2.describeTopics()
    return topics, vocab_broadcast


 


def lda_topics(topics, map_termID_to_Word):
        # Register the UDF
    udf_map_termID_to_Word = udf(map_termID_to_Word , ArrayType(StringType()))
    
    ldatopics_mapped = topics.withColumn("topic_desc", udf_map_termID_to_Word(topics.termIndices))
    
    topics_df = ldatopics_mapped.select(col("termweights"), col("topic_desc")).toPandas()
    return topics_df


def get_buyer_trends(indexed_table_df):
    tokenizedWord = tokenize_sentences(indexed_table_df)

    topics, vocab_broadcast = lda_model_service(tokenizedWord)
    def map_termID_to_Word(termIndices):
        words = []
        for termID in termIndices:
            words.append(vocab_broadcast.value[termID])
    
        return words
    trend_topics = lda_topics(topics, map_termID_to_Word)
    return trend_topics


def get_buyer_trends_service():
    """
    Retrieves and processes buyer trends by combining customer search data and buyer review data.

    This function performs the following steps:
    1. Fetches all buyer reviews and customer searches.
    2. Converts the fetched data into Pandas DataFrames, ensuring compatibility with Spark.
    3. Cleans the DataFrames by removing unnecessary columns (e.g., '_sa_instance_state').
    4. Creates Spark DataFrames from the cleaned Pandas DataFrames.
    5. Extracts and renames relevant columns from the Spark DataFrames:
       - Customer search queries are renamed to "content".
       - Buyer review texts are renamed to "content".
    6. Combines the two Spark DataFrames into a single DataFrame.
    7. Maps the combined DataFrame to include an index for each content entry.
    8. Passes the indexed DataFrame to the `get_buyer_trends` function to compute trends.

    Returns:
        trend: The result of the `get_buyer_trends` function, representing the computed buyer trends.
    """
    buyer_reviews = get_all_buyer_reviews()
    customer_searches = get_all_customer_searches()
    # customer_search_df = pd.DataFrame(customer_searches)
    customer_search_df = pd.DataFrame([cs.__dict__ for cs in customer_searches if hasattr(cs, '__dict__')])
    customer_search_df.drop('_sa_instance_state', axis=1, inplace=True, errors='ignore')
    # print("Columns in customer_search_df:", customer_search_df)

    buyer_review_df = pd.DataFrame([cs.__dict__ for cs in buyer_reviews if hasattr(cs, '__dict__')])
    buyer_review_df.drop('_sa_instance_state', axis=1, inplace=True, errors='ignore')
    # print("Buyer Reviews:", buyer_reviews)
    # table = spark.read.csv('customer_search.csv', header=True, inferSchema=True)
    table = spark.createDataFrame(customer_search_df)
    table2 = spark.createDataFrame(buyer_review_df)
    table_df = table.distinct().selectExpr("search_query as content")
    # table2 = spark.read.csv('buyer_review.csv', header=True, inferSchema=True)
    table2_df = table2.distinct().selectExpr("review_text as content")
    combined_table_df = table_df.union(table2_df)
    # print("Combined Table DataFrame:", combined_table_df)
    indexed_table_df = combined_table_df.rdd.map(lambda r: r['content']).zipWithIndex().toDF(["content", "index"])
    trend = get_buyer_trends(indexed_table_df)
    return trend

# trend = get_buyer_trends_service()
# print("Buyer Trends:", trend)
# import plotly.express as px
# import plotly.graph_objs as go
# from plotly.subplots import make_subplots
# def display_map():

#     topics_df = get_buyer_trends_service()
#     fig = make_subplots(rows=10, cols=1, start_cell="bottom-left")
#     for i in range(10):
#         fig.add_trace(px.bar(x=topics_df['topic_desc'].iloc[i], y=topics_df['termweights'].iloc[i])['data'][0], row=i+1, col=1)
    
#     fig.update_layout(height=1400, width=1050)
#     fig.show()

# display_map()