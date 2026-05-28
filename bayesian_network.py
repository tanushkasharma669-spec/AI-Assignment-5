

from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination


def build_model():
    model =DiscreteBayesianNetwork([
        ('Study',    'Grade'),
        ('Sleep',    'Grade'),
        ('Tuition',  'Grade'),
        ('Grade',    'Pass'),
        ('Attendance','Pass'),
    ])
    return model


def define_cpds():
    # P(Study)  0=Low, 1=High
    cpd_study = TabularCPD(
        variable='Study', variable_card=2,
        values=[[0.4], [0.6]],
        state_names={'Study': ['Low', 'High']}
    )

    # P(Sleep)  0=Poor, 1=Good
    cpd_sleep = TabularCPD(
        variable='Sleep', variable_card=2,
        values=[[0.35], [0.65]],
        state_names={'Sleep': ['Poor', 'Good']}
    )

    # P(Tuition)  0=No, 1=Yes
    cpd_tuition = TabularCPD(
        variable='Tuition', variable_card=2,
        values=[[0.55], [0.45]],
        state_names={'Tuition': ['No', 'Yes']}
    )

    # P(Attendance)  0=Low, 1=High
    cpd_attendance = TabularCPD(
        variable='Attendance', variable_card=2,
        values=[[0.3], [0.7]],
        state_names={'Attendance': ['Low', 'High']}
    )

    # P(Grade | Study, Sleep, Tuition)
    # Grade: 0=Poor, 1=Average, 2=Good
    # 8 parent combinations (2x2x2), each with 3 grade values
    cpd_grade = TabularCPD(
        variable='Grade', variable_card=3,
        values=[
            # Poor grade probabilities
            [0.70, 0.55, 0.50, 0.35, 0.45, 0.30, 0.20, 0.10],
            # Average grade probabilities
            [0.20, 0.30, 0.30, 0.35, 0.35, 0.40, 0.40, 0.30],
            # Good grade probabilities
            [0.10, 0.15, 0.20, 0.30, 0.20, 0.30, 0.40, 0.60],
        ],
        evidence=['Study', 'Sleep', 'Tuition'],
        evidence_card=[2, 2, 2],
        state_names={
            'Grade':   ['Poor', 'Average', 'Good'],
            'Study':   ['Low', 'High'],
            'Sleep':   ['Poor', 'Good'],
            'Tuition': ['No', 'Yes'],
        }
    )

    # P(Pass | Grade, Attendance)
    # Pass: 0=Fail, 1=Pass
    cpd_pass = TabularCPD(
        variable='Pass', variable_card=2,
        values=[
            # Fail probabilities
            [0.85, 0.65, 0.60, 0.40, 0.30, 0.10],
            # Pass probabilities
            [0.15, 0.35, 0.40, 0.60, 0.70, 0.90],
        ],
        evidence=['Grade', 'Attendance'],
        evidence_card=[3, 2],
        state_names={
            'Pass':       ['Fail', 'Pass'],
            'Grade':      ['Poor', 'Average', 'Good'],
            'Attendance': ['Low', 'High'],
        }
    )

    return [cpd_study, cpd_sleep, cpd_tuition, cpd_attendance, cpd_grade, cpd_pass]


def run_inference(model):
    infer = VariableElimination(model)

    print("\n" + "="*55)
    print("   STUDENT PERFORMANCE - BAYESIAN NETWORK INFERENCE")
    print("="*55)

    # Query 1 - Prior probability of passing
    result = infer.query(variables=['Pass'])
    print("\n[Query 1] Prior probability of passing (no evidence):")
    for state, prob in zip(result.state_names['Pass'], result.values):
        print(f"  Pass = {state:5s} : {prob:.4f}")

    # Query 2 - P(Pass | Study=High, Attendance=High)
    result = infer.query(
        variables=['Pass'],
        evidence={'Study': 'High', 'Attendance': 'High'}
    )
    print("\n[Query 2] P(Pass | Study=High, Attendance=High):")
    for state, prob in zip(result.state_names['Pass'], result.values):
        print(f"  Pass = {state:5s} : {prob:.4f}")

    # Query 3 - P(Pass | Study=Low, Sleep=Poor, Attendance=Low)
    result = infer.query(
        variables=['Pass'],
        evidence={'Study': 'Low', 'Sleep': 'Poor', 'Attendance': 'Low'}
    )
    print("\n[Query 3] P(Pass | Study=Low, Sleep=Poor, Attendance=Low):")
    for state, prob in zip(result.state_names['Pass'], result.values):
        print(f"  Pass = {state:5s} : {prob:.4f}")

    # Query 4 - P(Grade | Tuition=Yes, Sleep=Good)
    result = infer.query(
        variables=['Grade'],
        evidence={'Tuition': 'Yes', 'Sleep': 'Good'}
    )
    print("\n[Query 4] P(Grade | Tuition=Yes, Sleep=Good):")
    for state, prob in zip(result.state_names['Grade'], result.values):
        print(f"  Grade = {state:8s} : {prob:.4f}")

    # Query 5 - P(Grade | Study=High, Tuition=Yes, Sleep=Good)
    result = infer.query(
        variables=['Grade'],
        evidence={'Study': 'High', 'Tuition': 'Yes', 'Sleep': 'Good'}
    )
    print("\n[Query 5] P(Grade | Study=High, Tuition=Yes, Sleep=Good):")
    for state, prob in zip(result.state_names['Grade'], result.values):
        print(f"  Grade = {state:8s} : {prob:.4f}")

    # Query 6 - Most likely Pass state given all-good evidence
    result = infer.map_query(
        variables=['Pass', 'Grade'],
        evidence={'Study': 'High', 'Sleep': 'Good', 'Tuition': 'Yes', 'Attendance': 'High'}
    )
    print("\n[Query 6] MAP Query (best outcome | all favourable evidence):")
    for var, state in result.items():
        print(f"  {var:12s} = {state}")

    print("\n" + "="*55)
    print("  Inference complete.")
    print("="*55 + "\n")


def main():
    print("\nBuilding Bayesian Network...")
    model = build_model()

    print("Attaching CPDs...")
    cpds = define_cpds()
    model.add_cpds(*cpds)

    assert model.check_model(), "Model validation FAILED — check CPD tables."
    print("Model validated successfully.")

    run_inference(model)


if __name__ == "__main__":
    main()