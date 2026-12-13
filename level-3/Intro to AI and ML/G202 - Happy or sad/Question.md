# Program G202 (Happy or sad)

## Description

Train a small decision tree on labeled sentences after converting them into word counts.

## Project Components

- Review the sentiment classification task.
- Define labeled training sentences and test examples.
- Convert text into count vectors.
- Fit a decision tree and predict labels.
- Provide a function for classifying another sentence.

## Concepts Practiced

- Labeled data
- Count vectors
- Decision trees
- Prediction

## Dependencies

- Python packages `scikit-learn`.

## Known Limitations

- This example trains and evaluates a classifier on a small hard-coded dataset for practice. It only demonstrates the supplied examples.
- Pass a list containing one sentence to sentiment_classification. Passing a bare string raises a validation error.
