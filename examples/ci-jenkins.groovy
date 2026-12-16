pipeline {
  agent any
  stages {
    stage('TomlCheck') {
      steps { sh 'pip install -e . pytest && pytest -q' }
    }
  }
}
