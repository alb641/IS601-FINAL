# IS601 Final Project — Reflection

GitHub Repository: https://github.com/alb641/IS601-FINAL

## Overview

For my IS601 Final Project, I extended my existing FastAPI calculator application by developing a Calculation Analytics Dashboard. The goal was to build on the application's existing authentication and calculation management features while introducing a new way for users to understand their calculation activity.

## What I Implemented

I developed an analytics endpoint that retrieves calculation statistics for the authenticated user. The dashboard displays the total number of calculations, average result, most-used operation, largest result, and a breakdown of Add, Subtract, Multiply, and Divide operations.

I integrated the dashboard into the existing frontend and connected it to the backend API. The statistics refresh when calculations are created, edited, or deleted. I also accounted for users with no calculation history so that the dashboard displays appropriate empty-state values.

In addition to the feature itself, I updated the GitHub Actions workflow to support the final project repository and Docker Hub image. The workflow runs automated tests, builds and scans the Docker image, and deploys the image to Docker Hub.

## Testing and Challenges

One of the main challenges was adding the analytics functionality without disrupting the calculator, authentication, or existing BREAD operations. I focused on preserving the working application and extending it with the new feature.

Testing was important throughout development. I added tests for the analytics endpoint, authentication requirements, empty calculation history, and the dashboard's frontend display. The final local test run completed with **103 passing tests, 1 skipped test, and 0 failures**.

## What I Learned

I learned the importance of testing beyond whether a feature works under normal conditions. Authentication, empty data, asynchronous frontend behavior, and integration with existing functionality all need to be considered.

Another important takeaway was the value of maintaining a separate project repository and deployment workflow. This allowed me to develop the final project independently while keeping the original Module 14 assignment intact.

Overall, this project gave me an opportunity to apply the concepts covered throughout IS601 to a more complete application, while improving my experience with feature development, automated testing, version control, and CI/CD.