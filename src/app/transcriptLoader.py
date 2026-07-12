from youtube_transcript_api import YouTubeTranscriptApi
ytt_api=YouTubeTranscriptApi()
# video_id=""
def fetchTranscript(video_id:str)->str:
    try: 
        transcript_list=ytt_api.fetch(video_id, languages=['en','hi'])
        merged_transcript=" ".join([transcript.text for transcript in transcript_list])
        return merged_transcript
    except Exception as e:
        print("Error fetching transcript:", e)
        return ""


