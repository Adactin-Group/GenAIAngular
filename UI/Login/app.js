// app.js
angular.module('myApp', [])
.controller('LoginController', function($scope, $window) {
    $scope.login = function() {
        // Simulated login with hardcoded credentials (replace with your actual authentication logic)
        if ($scope.username === 'test' && $scope.password === 'test') {
            // Redirect to the Streamlit page upon successful login
            $window.location.href = 'http://localhost:8501/bot4.py'; 
            // startStreamlitServer();
        } else {
            alert('Invalid username or password');
        }
    };

    function startStreamlitServer() {
      $window.location.href ='http://localhost:8501/'
          .then(function(response) {
              console.log('Streamlit server started successfully:', response.data);
          })
          .catch(function(error) {
              console.error('Error starting Streamlit server:', error);
          });
  }

    $scope.cancel = function() {
        $scope.username = '';
        $scope.password = '';
    };
});
