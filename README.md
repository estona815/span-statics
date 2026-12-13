# Span Statics

Extract the ZIP and open **index.html** in Chrome. No server, installation, account or network is needed. The HTML contains the complete model and user interface.

## Try this first

Scroll to Prediction lab. A 60 N force acts 1.5 m along a 6 m span. Double the span. Does the right support still carry 15 N? Pick a prediction before revealing the answer. Now choose **Predict the left reaction**. The inputs stay fixed. Predict again before revealing the new answer. Which support takes the remaining load? Try the left endpoint next. Both choices now produce zero right reaction. The upper sliders and lower exercise run independently.

The silent demo shows the original right-side question, recorded before the left-side option was added. It starts with the paired prediction, tests the left endpoint and then uses the upper simulator. The English captions are also provided in demo.en.srt. With the sliders, the load position is a fraction of the span even though the readout shows meters. For an exact 12.5% setting, use the exercise rather than rounding on the whole-percent slider.

## Model

Let P be the applied downward force at distance x from the left support, and L the distance between supports. Taking moments about the left end gives R × L = P × x. Balancing vertical forces gives the left reaction P − R. A longer span with constant x reduces R when P and x are positive. At constant x/L the reaction is unchanged. Both drawings in the exercise use the same 12 m scale.

The beam is ideal, weightless and simply supported with one vertical static point load. This is an educational exercise. It does not model deflection, strength or safe load. Background on equilibrium and support reactions: Baker and Haynes, [Engineering Statics, example 8.3.2](https://engineeringstatics.org/pdf/statics.pdf#page=291). The textbook uses a different loading example. All graphics, examples and code here were generated for this exercise with OpenAI Codex. No external illustrations or measurements were imported.

## Reproduce

Optional automated check with Python 3, Playwright for Python and Chrome installed. From this folder run `python3 -B check.py` (allow about 5–15 seconds). It opens the local file offline, tests keyboard interaction and reset at widths 320, 390 and 1280, compares all 23,331 discrete combinations with exact integer hundredths, and checks all three choices for both supports across 15 paired exercises. No learner study, physical experiments or cross-browser claims.
