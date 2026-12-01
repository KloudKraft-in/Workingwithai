# Token Prediction Notes

## Run 1
00 Internal Server Error while processing (completed as: "The web server returned HTTP 500 Internal Server Error while processing")

## Run 2
00 Internal Server Error while processing (completed as: "The web server returned HTTP 500 Internal Server Error while processing")

## Run 3
00 Internal Server Error while processing (completed as: "The web server returned HTTP 500 Internal Server Error while processing")

## Observation
All three runs returned the exact same top-probability completion ("00 Internal Server Error while processing") because HTTP 500 is strongly dominant in training text, though LLM generation remains probabilistic token-by-token sampling rather than a deterministic lookup.

## Concept answers
Token prediction: An LLM predicts the most statistically likely next token (word or word piece) based on the preceding sequence of tokens.
Why confident: Because the model is trained to produce fluent, natural-sounding continuations regardless of whether a detail is verified.
Probabilistic: Probabilistic means the output is sampled from token probabilities—it may repeat when one completion dominates or vary across runs, so operations engineers must verify every AI output against official docs.
