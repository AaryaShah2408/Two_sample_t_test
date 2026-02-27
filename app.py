import streamlit as st
import numpy as np
from statistics import stdev
from scipy.stats import t
from scipy import stats

st.title("Two Sample t-Test App")

st.write("Enter sample values separated by commas")

sample1_input = st.text_input("Sample 1")
sample2_input = st.text_input("Sample 2")

alternative = st.selectbox(
    "Select Alternative Hypothesis",
    ["two-sided", "left", "right"]
)

def two_sample(a, b, alternative):
    
    xbar1 = np.mean(a)
    xbar2 = np.mean(b)
    sd1 = stdev(a)
    sd2 = stdev(b)
    n1 = len(a)
    n2 = len(b)
    
    alpha = 0.05 / 2
    df = n1 + n2 - 2
    
    se = np.sqrt((sd1**2 / n1) + (sd2**2 / n2))
    
    tcal = ((xbar1 - xbar2) - 0) / se
    
    if alternative == "two-sided":
        p_value = 2 * (1 - t.cdf(abs(tcal), df))
    elif alternative == "left":
        p_value = t.cdf(tcal, df)
    elif alternative == "right":
        p_value = 1 - t.cdf(tcal, df)
    
    scipy_result = stats.ttest_ind(a, b, alternative=alternative, equal_var=False)
    
    return tcal, p_value, scipy_result

if st.button("Run Test"):
    
    try:
        a = list(map(float, sample1_input.split(",")))
        b = list(map(float, sample2_input.split(",")))
        
        tcal, p_value, scipy_result = two_sample(a, b, alternative)
        
        st.subheader("Manual Calculation")
        st.write("t-value:", tcal)
        st.write("p-value:", p_value)
        
        st.subheader("Scipy Result")
        st.write(scipy_result)
        
    except:
        st.error("Please enter valid numeric values separated by commas.")