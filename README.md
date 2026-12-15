# Span Statics

**[Run Span Statics in your browser](https://estona815.github.io/span-statics/)** · [Jump to the prediction lab](https://estona815.github.io/span-statics/#lesson)

**Offline option.** Extract the ZIP and open **index.html** in Chrome. No server, installation, account or network is needed. The HTML contains the complete model and user interface.

## Recreate a hidden load

[Open the six cases](https://estona815.github.io/span-statics/metres.html) or open **metres.html** offline. Choose an explanation before you move the load. Below the answer, use the slider or arrow keys to match the reading. The slider moves in half metres, so you can reach 6 m on a 9 m span exactly. The original simulator’s half-percent steps skip that point.

In case four, try 5.5 m, 6 m and 6.5 m. Compare the moments with the target of 360 N·m. In case six, move from end to end. Why does a match tell you nothing about position this time? These are ideal simulated readings. No student outcomes have been measured.

## Try this first

Scroll to Prediction lab. A 60 N force acts 1.5 m along a 6 m span. Double the span. Does the right support still carry 15 N? Pick a prediction before revealing the answer. Now choose **Predict the left reaction**. The inputs stay fixed. Predict again before revealing the new answer. Which support takes the remaining load? Try the left endpoint next. Both choices now produce zero right reaction. After answering, choose Try A above or Try B above to copy a case into the simulator. Adjusting sliders leaves the original exercise unchanged.

The silent demo shows the original right-side question, recorded before the left-side option was added. It starts with the paired prediction, tests the left endpoint and then uses the upper simulator. The English captions are also provided in demo.en.srt. With the sliders, the load position is a fraction of the span even though the readout shows meters. The recorded version predates the transfer buttons and half-percent steps. Choose A to see 12.5% and 7.50 N on the right, then press Right once to see 13% and 7.80 N. A third decimal is shown when needed.

## Model

Let P be the applied downward force at distance x from the left support, and L the distance between supports. Taking moments about the left end gives R × L = P × x. Balancing vertical forces gives the left reaction P − R. A longer span with constant x reduces R when P and x are positive. At constant x/L the reaction is unchanged. Both drawings in the exercise use the same 12 m scale.

The beam is ideal, weightless and simply supported with one vertical static point load. This is an educational exercise. It does not model deflection, strength or safe load. Background on equilibrium and support reactions: Baker and Haynes, [Engineering Statics, example 8.3.2](https://engineeringstatics.org/pdf/statics.pdf#page=291). The textbook uses a different loading example. All graphics, examples and code here were generated for this exercise with OpenAI Codex. No external illustrations or measurements were imported.

## Reproduce

Optional automated check with Python 3, Playwright for Python and Chrome installed. From this folder run `python3 -B check.py` (allow about up to a minute). It opens the local file offline, tests keyboard interaction and reset at widths 320, 390 and 1280, compares all 46,431 discrete combinations with exact integer thousandths, and checks all three choices for both supports across 15 paired exercises. No learner study, physical experiments or cross-browser claims.


## Testing the short landscape layout

Run `python3 -B layout.py` with the same test dependencies. This separate browser test taps each case after predicting each support. It checks that the explanation fits, the transferred slider and both reactions are visible together, and a keyboard step updates the result. The six Chrome viewport sizes are simulated. This does not measure learning outcomes or device compatibility. The demo predates the compact landscape layout.

## Which distance enters the equation?

After you predict, the dot under each beam marks the opposite support. The green line measures from that support to the load. For the left reaction in the default example, A uses 10.5 m and B uses 9 m. Divide each load moment by the 12 m span to get 52.50 N and 45.00 N. Switch sides to use the other pivot. When the point and pivot coincide the line has zero length. The original video predates the distance marks.
