// Jenkins pr-check for the Flutter iPad app. Runs on the m1-macos agent
// (label 'macos'); Flutter and CocoaPods come from Homebrew there.
pipeline {
    agent { label 'macos' }

    options {
        timestamps()
        timeout(time: 45, unit: 'MINUTES')
        disableConcurrentBuilds()
    }

    environment {
        PATH = "/opt/homebrew/bin:/usr/local/bin:${env.PATH}"
        LANG = 'en_US.UTF-8'
        CI = 'true'
        FLUTTER_SUPPRESS_ANALYTICS = 'true'
    }

    stages {
        stage('Tool versions') {
            steps {
                sh 'flutter --version'
                sh 'pod --version'
                sh 'xcodebuild -version'
            }
        }
        stage('Pub get') {
            steps {
                dir('ipad_map_app') {
                    sh 'flutter pub get'
                }
            }
        }
        stage('Analyze') {
            steps {
                dir('ipad_map_app') {
                    sh 'flutter analyze --no-fatal-infos'
                }
            }
        }
        stage('Test') {
            steps {
                dir('ipad_map_app') {
                    sh 'flutter test'
                }
            }
        }
        stage('iOS build') {
            steps {
                dir('ipad_map_app') {
                    // Shared with cloudstack-ios (CS-512): one Xcode build at a
                    // time on m1. macOS has no flock, so the lock is an atomic
                    // mkdir of $HOME/.cloudstack-xcode.lock, released on exit.
                    sh '''#!/bin/bash
                        set -eu
                        LOCK="$HOME/.cloudstack-xcode.lock"
                        waited=0
                        until mkdir "$LOCK" 2>/dev/null; do
                            if [ "$waited" -ge 1800 ]; then
                                echo "Timed out after 30 min waiting for $LOCK" >&2
                                exit 1
                            fi
                            echo "Waiting for Xcode lock $LOCK (${waited}s)"
                            sleep 10
                            waited=$((waited + 10))
                        done
                        trap 'rmdir "$LOCK" 2>/dev/null || true' EXIT
                        echo "Acquired Xcode lock $LOCK"
                        flutter build ios --simulator --no-codesign
                    '''
                }
            }
        }
    }
}
