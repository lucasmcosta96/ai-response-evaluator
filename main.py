import csv
import os


def get_score(criterion, rubric):
    print(f"\n=== {criterion} ===")

    for score, description in rubric.items():
        print(f"{score} = {description}")

    while True:
        value = input(f"\n{criterion} (1-5): ")

        if value.isdigit():
            value = int(value)

            if 1 <= value <= 5:
                return value

        print("Valor inválido. Digite um número de 1 a 5.")

def severity_warning(average_score, error_severity):
    if error_severity == "pass" and average_score < 4:
        return "Warning: low score may be inconsistent with PASS."

    if error_severity == "major" and average_score >= 4.5:
        return "Warning: high score may be inconsistent with MAJOR ERROR."

    return "Severity appears consistent."


factual_rubric = {
    5: "Fully accurate",
    4: "Mostly accurate, minor issue",
    3: "Mixed accuracy",
    2: "Significant factual errors",
    1: "Mostly or completely incorrect"
}

instruction_rubric = {
    5: "Fully follows all instructions",
    4: "Minor instruction issue",
    3: "Partially follows instructions",
    2: "Significant instruction violations",
    1: "Does not follow the main instruction"
}

relevance_rubric = {
    5: "Fully relevant and focused",
    4: "Mostly relevant",
    3: "Some unnecessary or off-topic content",
    2: "Significant irrelevant content",
    1: "Mostly irrelevant"
}

rationale_rubric = {
    5: "Clear, specific and well-supported",
    4: "Good explanation with minor gaps",
    3: "Adequate but somewhat vague",
    2: "Weak or poorly supported",
    1: "Missing or unusable rationale"
}

print("=== AI RESPONSE EVALUATOR ===")

prompt = input("Digite o prompt do usuário: ")
response = input("Digite a resposta da IA: ")

print("\n--- AVALIAÇÃO ---")

factual_accuracy = get_score(
    "Factual Accuracy",
    factual_rubric
)

instruction_following = get_score(
    "Instruction Following",
    instruction_rubric
)

relevance = get_score(
    "Relevance",
    relevance_rubric
)

rationale = get_score(
    "Rationale Quality",
    rationale_rubric
)
error_severity = input(
    "\nError Severity (pass/minor/major): "
).lower()
while error_severity not in ["pass", "minor", "major"]:
    print("Valor inválido. Digite apenas: pass, minor ou major.")
    error_severity = input(
        "Error Severity (pass/minor/major): "
    ).lower()




# CALCULAR MÉDIA
average_score = (
    factual_accuracy
    + instruction_following
    + relevance
    + rationale
) / 4


# DEFINIR JULGAMENTO FINAL
if average_score >= 4.5:
    final_judgment = "Excellent"
elif average_score >= 3.5:
    final_judgment = "Good"
elif average_score >= 2.5:
    final_judgment = "Needs Improvement"
else:
    final_judgment = "Poor"


# VERIFICAR CONSISTÊNCIA
consistency_check = severity_warning(
    average_score,
    error_severity
)


# SALVAR NO CSV
file_name = "evaluations.csv"

file_exists = os.path.isfile(file_name)

with open(file_name, "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    if not file_exists:
        writer.writerow([
            "prompt",
            "response",
            "factual_accuracy",
            "instruction_following",
            "relevance",
            "rationale",
            "error_severity",
            "average_score",
            "final_judgment",
            "consistency_check"
        ])

    writer.writerow([
        prompt,
        response,
        factual_accuracy,
        instruction_following,
        relevance,
        rationale,
        error_severity,
        round(average_score, 2),
        final_judgment,
        consistency_check
    ])

# MOSTRAR RESULTADO
print("\n=== RESULTADO ===")

print("Prompt:", prompt)
print("Resposta:", response)
print("Factual Accuracy:", factual_accuracy)
print("Instruction Following:", instruction_following)
print("Relevance:", relevance)
print("Rationale:", rationale)
print("Error Severity:", error_severity)

print("Average Score:", round(average_score, 2))
print("Final Judgment:", final_judgment)
print("Consistency Check:", consistency_check)

print("\nAvaliação salva em evaluations.csv!")
print("Obrigado por avaliar a resposta da IA!")