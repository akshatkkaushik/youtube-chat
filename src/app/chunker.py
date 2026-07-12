from langchain_text_splitters import RecursiveCharacterTextSplitter
# from transcriptLoader import fetchTranscript
splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)
def textSplitter(merged_transcript:str)->list:
    try:
        splits=splitter.split_text(merged_transcript)
        return splits
    except Exception as e:
        print("error splitting the text",e)
        return []

# video_id="tWVWeAqZ0WU"
# merged_ts=fetchTranscript(video_id)
# chunks=textSplitter(merged_ts)

