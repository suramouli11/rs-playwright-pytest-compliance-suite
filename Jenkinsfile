pipeline {
  agent any
  stages {
    stage('Install') {
      steps { sh 'pip install -r requirements.txt' }
    }
    stage('Parallel Test Execution') {
      steps { sh 'pytest -n auto --junitxml=reports/junit.xml' }
    }
    stage('Quality Gate') {
      steps { sh 'python scripts/quality_gate.py reports/xray_results.json --min-pass-rate 98.0' }
    }
  }
  post {
    always { junit 'reports/junit.xml' }
  }
}
