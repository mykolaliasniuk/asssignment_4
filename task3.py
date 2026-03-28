def analyze_methods(data):
    report = {}
    for each in data:
        method = each["method"]
        error = each["error"]
        time_ms = each["time_ms"]

        if method not in report:
            report[method] = {
                "max_error": error,
                "tot_time_ms": 0.0,
                "iteration_cou": 0
            }

        if error>report[method]["max_error"]:
            report[method]["max_error"] = error


        report[method]["tot_time_ms"] += time_ms
        report[method]["iteration_cou"] += 1
    return report






experiments_data = [
{"method": "Euler", "iteration": 1, "error": 0.15,
"time_ms": 1.2},
{"method": "Runge-Kutta", "iteration": 1, "error": 0.01,
"time_ms": 3.5},
{"method": "Euler", "iteration": 2, "error": 0.18,
"time_ms": 1.3},
{"method": "Runge-Kutta", "iteration": 2, "error": 0.008,
"time_ms": 3.6},
{"method": "Euler", "iteration": 3, "error": 0.22,
"time_ms": 1.2},
{"method": "Newton", "iteration": 1, "error": 0.05,
"time_ms": 2.1}
]
final_report = analyze_methods(experiments_data)
import json
print(json.dumps(final_report, indent=2))