#!/usr/bin/env python3
import os
import sys

import aws_cdk as cdk

from cdk_streamlit_rag.cdk_streamlit_rag_stack import CdkStreamlitRagStack

app = cdk.App()

# If not provided, default to 'dev'
config = app.node.try_get_context("config") or "dev"
config = app.node.try_get_context(config)
if not config:
    sys.exit("Context variable 'config' missing on CDK command (e.g. '-c config=dev')")

streamlit_stack = CdkStreamlitRagStack(
    app,
    "StreamlitRagStack",
    env=cdk.Environment(
        account=os.environ.get("CDK_DEFAULT_ACCOUNT", None),
        region=os.environ.get("CDK_DEFAULT_REGION", None),
    ),
    config=config
    # If you don't specify 'env', this stack will be environment-agnostic.
    # Account/Region-dependent features and context lookups will not work,
    # but a single synthesized template can be deployed anywhere.
    # Uncomment the next line to specialize this stack for the AWS Account
    # and Region that are implied by the current CLI configuration.
    # env=cdk.Environment(account=os.getenv('CDK_DEFAULT_ACCOUNT'), region=os.getenv('CDK_DEFAULT_REGION')),
    # Uncomment the next line if you know exactly what Account and Region you
    # want to deploy the stack to. */
    # env=cdk.Environment(account='123456789012', region='us-east-1'),
    # For more information, see https://docs.aws.amazon.com/cdk/latest/guide/environments.html
)


# Tags are applied to all tagable resources in the stack
if config["Tags"]:
    for key, value in config["Tags"].items():
        cdk.Tags.of(streamlit_stack).add(key=key, value=value)
        # cdk.Tag.add(scope=main_app, key=key, value=value)

cdk.Tags.of(streamlit_stack).add("ProjectName", config["ProjectName"])
cdk.Tags.of(streamlit_stack).add("Environment", config["Environment"])

app.synth()
