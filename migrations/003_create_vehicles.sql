DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'truck_type') THEN
        CREATE TYPE truck_type AS ENUM ('REEFER', 'TILT', 'FLATBED', 'BOX', 'TANKER');
    END IF;
END $$;

CREATE TABLE IF NOT EXISTS vehicles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    carrier_id UUID NOT NULL,
    plate_number TEXT NOT NULL,
    type truck_type NOT NULL,
    max_weight NUMERIC(12,2) NOT NULL CHECK (max_weight > 0),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_vehicles_carrier
        FOREIGN KEY (carrier_id)
        REFERENCES users(id)
        ON DELETE CASCADE
);

CREATE TRIGGER trg_vehicles_set_updated_at
BEFORE UPDATE ON vehicles
FOR EACH ROW
EXECUTE FUNCTION set_updated_at();
