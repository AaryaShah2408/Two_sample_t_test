import streamlit as st
import numpy as np
from statistics import stdev
from scipy.stats import t
from scipy import stats

st.set_page_config(page_title="Two Sample t-Test", layout="centered")

st.title("Two Sample t-Test App")

st.write("Enter sample values separated by commas (e.g., 10,12,14,15)")

# Inputs
sample1_input = st.text_input("Sample 1")
sample2_input = st.text_input("Sample 2")

alternative = st.selectbox(
    "Select Alternative Hypothesis",
    ["two-sided", "left", "right"]
)

alpha = st.slider("Select Significance Level (α)", 0.01, 0.10, 0.05)

st.markdown("---")

def two_sample(a, b, alternative, alpha):
    
    xbar1 = np.mean(a)
    xbar2 = np.mean(b)
    sd1 = stdev(a)
    sd2 = stdev(b)
    n1 = len(a)
    n2 = len(b)
    
    df = n1 + n2 - 2
    
    se = np.sqrt((sd1**2 / n1) + (sd2**2 / n2))
    
    tcal = (xbar1 - xbar2) / se
    
    # Manual p-value
    if alternative == "two-sided":
        p_value = 2 * (1 - t.cdf(abs(tcal), df))
    elif alternative == "left":
        p_value = t.cdf(tcal, df)
    elif alternative == "right":
        p_value = 1 - t.cdf(tcal, df)
    
    # SciPy result
    scipy_result = stats.ttest_ind(a, b, alternative=alternative, equal_var=False)
    
    return tcal, p_value, scipy_result


if st.button("Run Test"):
    
    try:
        a = list(map(float, sample1_input.split(",")))
        b = list(map(float, sample2_input.split(",")))
        
        tcal, p_value, scipy_result = two_sample(a, b, alternative, alpha)
        
        st.subheader("Manual Calculation")
        st.write("t-value:", round(tcal, 4))
        st.write("p-value:", round(p_value, 4))
        
        st.subheader("SciPy Result")
        st.write("t-statistic:", round(scipy_result.statistic, 4))
        st.write("p-value:", round(scipy_result.pvalue, 4))
        
        st.subheader("Hypothesis")
        st.write("H₀: μ₁ = μ₂")
        
        if alternative == "two-sided":
            st.write("H₁: μ₁ ≠ μ₂")
        elif alternative == "left":
            st.write("H₁: μ₁ < μ₂")
        elif alternative == "right":
            st.write("H₁: μ₁ > μ₂")
        
        st.subheader("Conclusion")
        
        if scipy_result.pvalue < alpha:
            st.success("Reject Null Hypothesis (Significant Difference)")
        else:
            st.info("Fail to Reject Null Hypothesis (No Significant Difference)")
    
    except:
        st.error("Please enter valid numeric values separated by commas.")