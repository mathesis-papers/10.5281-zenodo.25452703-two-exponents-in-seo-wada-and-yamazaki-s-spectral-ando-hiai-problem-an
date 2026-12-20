Two exponents in Seo, Wada and Yamazaki's spectral Ando–Hiai problem: an extension of Kang's counterexamples

Haobo Ma and Wenlin Zhang, 19 December 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using "tectonic note.tex" or run "pdflatex note.tex" twice with Latin Modern, AMS, booktabs, array, geometry, hyperref and xurl installed. All references are in note.tex.

For 0<s≤r≤1 except r=s=1, a fixed first matrix and a suitable second matrix give strict counterexamples near weight zero, uniformly on compact sets. Swapping gives the other ordering near one. The pinned Lean result proves the finite-dimensional diagonal refutation, and counterexample proves the pointwise weak-order family near zero. The independent powers, strict order, uniformity and corollaries have written proofs.
https://github.com/the-omega-institute/trureturing/blob/ccb8753117b2deca0b642a7d4b3a5cdfd3f50e09/D5/S3/Quantum/Matrix/SeoWadaYamazakiAndoHiaiRefutation.lean

Run "python3 check_transport.py" for the three entries of the transport identity and its determinant in equation (3). For x=exp(-ar/2) and y=exp(-su), write N for 4x times the numerator and Z for four times the squared denominator. N has diagonal entries a,d in the script and off-diagonal sqrt(3)c. The scaled transport is N/(2x sqrt(Z)). The checker clears this denominator in the Riccati equation and in det(N)=4xyZ. Each residual has degree at most four separately in x and y. Interpolation first in x and then in y makes the 25 integer evaluations conclusive. The asymptotic and order arguments are in Section 2.
