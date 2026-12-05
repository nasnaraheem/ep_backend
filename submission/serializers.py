from rest_framework import serializers
from submission.models import Submission
from 

class SubmissionSerializer(serializers.ModelSerializer):

    class Meta:

        model=Submission
        fields="__all__"
        read_only_fields=["id"]


    def get_answer(self,obj):

        answer_object=