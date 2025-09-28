/// <reference types="cypress" />

describe('🌐 Cypress API & Network Testing Suite', () => {
  
  it('should test API endpoints with intercepts', () => {
    // Test JSONPlaceholder API
    cy.interceptAndValidate('GET', '**/posts/1', 'getPost')
    cy.visit('https://jsonplaceholder.typicode.com')
    
    cy.request('GET', 'https://jsonplaceholder.typicode.com/posts/1').then((response) => {
      if (response.status === 200 && response.body.id === 1) {
        cy.assessThreatLevel('API_Endpoint_Validation', 'PASS', 'JSONPlaceholder API working correctly')
      } else {
        cy.assessThreatLevel('API_Endpoint_Validation', 'FAIL', 'API response invalid')
      }
    })
  })

  it('should validate network performance', () => {
    const startTime = Date.now()
    
    cy.request('https://jsonplaceholder.typicode.com/posts').then((response) => {
      const responseTime = Date.now() - startTime
      
      if (responseTime > 5000) {
        cy.assessThreatLevel('Network_Performance', 'MEDIUM', `Slow API response: ${responseTime}ms`)
      } else if (responseTime > 2000) {
        cy.assessThreatLevel('Network_Performance', 'LOW', `Acceptable response time: ${responseTime}ms`)
      } else {
        cy.assessThreatLevel('Network_Performance', 'PASS', `Fast response time: ${responseTime}ms`)
      }
    })
  })

  it('should test offline scenarios', () => {
    cy.visit('https://example.com')
    
    // Simulate offline condition
    cy.window().then((win) => {
      cy.stub(win.navigator, 'onLine').value(false)
      cy.window().trigger('offline')
      
      // Check if app handles offline gracefully
      cy.get('body').then(($body) => {
        if ($body.text().includes('offline') || $body.text().includes('connection')) {
          cy.assessThreatLevel('Offline_Handling', 'PASS', 'App shows offline message')
        } else {
          cy.assessThreatLevel('Offline_Handling', 'LOW', 'No offline handling detected')
        }
      })
    })
  })

  it('should validate CORS configurations', () => {
    cy.request({
      method: 'OPTIONS',
      url: 'https://jsonplaceholder.typicode.com/posts',
      headers: {
        'Origin': 'https://example.com',
        'Access-Control-Request-Method': 'GET'
      },
      failOnStatusCode: false
    }).then((response) => {
      const corsHeaders = response.headers['access-control-allow-origin']
      
      if (corsHeaders && (corsHeaders === '*' || corsHeaders.includes('example.com'))) {
        cy.assessThreatLevel('CORS_Configuration', 'PASS', 'CORS properly configured')
      } else {
        cy.assessThreatLevel('CORS_Configuration', 'MEDIUM', 'CORS may be restrictive')
      }
    })
  })
})
