using UnityEngine;

[RequireComponent(typeof(Rigidbody))]
public class CarController : MonoBehaviour
{
    [Header("Driving")]
    [SerializeField] private float acceleration = 22f;
    [SerializeField] private float maxSpeed = 28f;
    [SerializeField] private float steeringSpeed = 85f;
    [SerializeField] private float brakeStrength = 35f;
    [SerializeField] private float grip = 5f;
    private Rigidbody body;
    private float throttle, steering;

    private void Awake()
    {
        body = GetComponent<Rigidbody>();
        body.centerOfMass = new Vector3(0f, -0.45f, 0f);
    }

    private void Update()
    {
        throttle = Input.GetAxis("Vertical");
        steering = Input.GetAxis("Horizontal");
    }

    private void FixedUpdate()
    {
        Vector3 forwardVelocity = Vector3.Project(body.velocity, transform.forward);
        if (Mathf.Abs(forwardVelocity.magnitude) < maxSpeed)
            body.AddForce(transform.forward * throttle * acceleration, ForceMode.Acceleration);

        if (Input.GetKey(KeyCode.Space) && body.velocity.sqrMagnitude > 0.1f)
            body.AddForce(-body.velocity.normalized * brakeStrength, ForceMode.Acceleration);

        float speedFactor = Mathf.Clamp01(body.velocity.magnitude / 4f);
        float direction = Vector3.Dot(body.velocity, transform.forward) >= 0 ? 1f : -1f;
        body.MoveRotation(body.rotation * Quaternion.Euler(0f, steering * steeringSpeed * speedFactor * direction * Time.fixedDeltaTime, 0f));
        Vector3 lateral = transform.right * Vector3.Dot(body.velocity, transform.right);
        body.AddForce(-lateral * grip, ForceMode.Acceleration);
    }
}