
from rest_framework.views import APIView
from rest_framework.response import Response
class TranscriptList(APIView):
    def get(self, request):
        return Response({'detail':'Transcripts endpoints placeholder. Implement transcription service integration here.'})
