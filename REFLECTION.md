
# IS601 Module 14 — Assignment Reflection

GitHub Repository: https://github.com/alb641/IS601-MOD14

## Overview

Module 14 focused on expanding the existing FastAPI calculator application by implementing BREAD operations: Browse, Read, Edit, Add, and Delete. Building on the authentication features from Module 13, I added functionality that allows registered users to manage their saved calculations through a frontend interface.

## What I Implemented

I expanded the calculator application to support all five BREAD operations. Users can create calculations, view their saved calculation history, retrieve individual calculations, edit existing calculations, and delete records.

I also connected these features to the existing authentication system. Each calculation is associated with the user who created it, and the backend restricts users to accessing only their own calculation records. This helps protect individual user data.

On the frontend, I added a BREAD interface that communicates with the FastAPI endpoints. I also included client-side validation for numeric inputs, supported operations, and division by zero.

## Testing and Challenges

One of the main challenges was integrating the new functionality without disrupting the calculator and authentication features that were already working. I wanted to build on the existing application rather than replace working components.

I also expanded the Playwright end-to-end tests to cover the complete BREAD workflow, including creating, viewing, editing, and deleting calculations. Additional tests verify division-by-zero validation, unauthorized access, and that users cannot retrieve another user's calculations.

Another important part of testing was ensuring that the application and test suite used the correct PostgreSQL database. I configured the test environment to use the dedicated test database so that testing would not interfere with the development database.

My final local test run resulted in 99 passing tests, 1 skipped test, and 83% overall code coverage.

## What I Learned

This assignment helped gain a better understanding of why access control must be enforced on the backend rather than relying only on what the frontend displays. Testing the application from the perspective of multiple users helped demonstrate the importance of keeping user records separate.

This module gave me more experience extending an existing application, testing its functionality, and maintaining the features that were already in place.
