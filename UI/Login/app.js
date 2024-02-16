angular.module('loginApp', ['ngRoute'])
  .config(function($routeProvider) {
    $routeProvider
      .when('/login', {
        templateUrl: 'login.html',
        controller: 'LoginController',
        controllerAs: 'loginCtrl'
      })
      .when('/home', {
        templateUrl: 'home.html',
        controller: 'HomeController',
        controllerAs: 'homeCtrl'
      })
      .otherwise({ redirectTo: '/login' });
  })
  .controller('LoginController', function($location) {
    var vm = this;
    
    vm.login = function() {
      // Perform login logic here (e.g., send request to server)
      if (vm.username === 'user' && vm.password === 'password') {
        // Successful login
        $http.post('/run-bot-script') // Make HTTP request to run bot script
        .then(function(response) {
          // Handle success response
          $location.path('/home'); // Redirect to home page
        })
        .catch(function(error) {
          // Handle error
          console.error('Error running bot script:', error);
        });
      } else {
        // Failed login
        vm.errorMessage = 'Invalid username or password';
      }
    };
  })
  .controller('HomeController', function() {
    // Your home controller logic here
  });
