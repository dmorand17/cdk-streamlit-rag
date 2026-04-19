import aws_cdk as core
import aws_cdk.assertions as assertions

from cdk_streamlit_rag.cdk_streamlit_rag_stack import CdkStreamlitRagStack

# example tests. To run these tests, uncomment this file along with the example
# resource in cdk_streamlit_rag/cdk_streamlit_rag_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = CdkStreamlitRagStack(app, "cdk-streamlit-rag")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })
