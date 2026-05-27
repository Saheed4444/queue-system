import streamlit as st
import math

st.title("Queueing System Analysis")

st.header("Input Queue Values")

arrival_rate = st.number_input("Arrival Rate (gamma/hour or lambda)", min_value=0.1)
service_rate = st.number_input("Service Rate (mu/hour)", min_value=0.1)
n = st.number_input("Enter value of n", min_value=1)

if st.button("Analyze Queue"):

    if arrival_rate >= service_rate:
        st.error("System is unstable because lambda must be less than mu")

    else:
        rho = arrival_rate / service_rate

        L = arrival_rate / (service_rate - arrival_rate)

        Lq = (arrival_rate ** 2) / (service_rate * (service_rate - arrival_rate))

        W = 1 / (service_rate - arrival_rate)

        Wq = arrival_rate / (service_rate * (service_rate - arrival_rate))

        P1 = (1 - rho) * rho

        Pn = (1 - rho) * (rho ** n)

        little_l = arrival_rate * W

        little_lq = arrival_rate * Wq

        st.success("Queue Analysis Complete")

        st.subheader("Results")

        st.write(f"Kendall Notation: M/M/1")
        st.write(f"Traffic Intensity (rho): {rho:.4f}")
        st.write(f"Length of System (L): {L:.4f}")
        st.write(f"Length of Queue (Lq): {Lq:.4f}")
        st.write(f"Waiting Time in System (W): {W:.4f} hours")
        st.write(f"Waiting Time in Queue (Wq): {Wq:.4f} hours")
        st.write(f"Probability of One Person in System (P1): {P1:.4f}")
        st.write(f"Probability of {n} Persons in System (Pn): {Pn:.4f}")
        st.write(f"Little Equation (L = lambdaW): {little_l:.4f}")
        st.write(f"Little Equation (Lq = lambdaWq): {little_lq:.4f}")