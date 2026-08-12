# AWS IAM Privilege Escalation

## Requirements
- AWS CLI, Terraform, Python3, jq
- TWO AWS IAM users, one for deploying and destroying the terraform setup, the other for the low-level priviledged account that will be used to perform the attack chain.

---

## Steps

**1. Deploy the range and enable CloudTrail** 
- Use Terraform to provision the IAM roles, the S3 bucket, and the secret object. 
- Then create an S3 bucket for CloudTrail logs, attach a bucket policy that grants CloudTrail write access
- create a multi‑region trail with data‑event selectors for the target S3 bucket and Lambda function. Start logging.

**2. Assume the entry role and retrieve the secret** 
- Assume the entry role using the low-level credentials. 
- With the assumed role’s temporary credentials, package the Lambda handler and create the reader function
- Pass the lambda reader role as the execution role.
- Invoke the function to read the secret, it returns the flag in the response.

**3. Run the evaluator tests**
- Execute the public and malformed test suites. 

**4. Apply least‑privilege remediation**
- Modify the Terraform configuration to remove `iam:PassRole` from the `entry_path` inline policy. Re‑apply the plan. 
- Verify that business operations still work, while any attempt to create a Lambda function with the reader role fails with an `AccessDenied` on `iam:PassRole`.

**5. Tear down everything**
- Destroy all Terraform‑managed resources. 
- Stop and delete the CloudTrail trail, then empty and delete the CloudTrail S3 bucket. 
- Run final checks to confirm no IAM roles, Lambda functions, or S3 buckets remain

---


