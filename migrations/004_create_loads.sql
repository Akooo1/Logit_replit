DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'load_status') THEN
        CREATE TYPE load_status AS ENUM ('PENDING', 'BIDDING', 'MATCHED', 'IN_TRANSIT', 'DELIVERED');
    END IF;
END $$;

CREATE OR REPLACE FUNCTION enforce_load_status_transition()
RETURNS TRIGGER AS $$
BEGIN
    IF TG_OP = 'INSERT' THEN
        IF NEW.status IS DISTINCT FROM 'PENDING' THEN
            RAISE EXCEPTION 'New loads must start at PENDING status';
        END IF;
        RETURN NEW;
    END IF;

    IF NEW.status = OLD.status THEN
        RETURN NEW;
    END IF;

    IF NOT (
        (OLD.status = 'PENDING' AND NEW.status = 'BIDDING')
        OR (OLD.status = 'BIDDING' AND NEW.status = 'MATCHED')
        OR (OLD.status = 'MATCHED' AND NEW.status = 'IN_TRANSIT')
        OR (OLD.status = 'IN_TRANSIT' AND NEW.status = 'DELIVERED')
    ) THEN
        RAISE EXCEPTION 'Invalid load status transition: % -> %', OLD.status, NEW.status;
    END IF;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TABLE IF NOT EXISTS loads (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    shipper_id UUID NOT NULL,
    origin_city TEXT NOT NULL,
    destination_city TEXT NOT NULL,
    cargo_type TEXT NOT NULL,
    weight NUMERIC(12,2) NOT NULL CHECK (weight > 0),
    price_offered NUMERIC(14,2) NOT NULL CHECK (price_offered >= 0),
    status load_status NOT NULL DEFAULT 'PENDING',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_loads_shipper
        FOREIGN KEY (shipper_id)
        REFERENCES users(id)
        ON DELETE CASCADE
);

CREATE TRIGGER trg_loads_enforce_status_transition
BEFORE INSERT OR UPDATE OF status ON loads
FOR EACH ROW
EXECUTE FUNCTION enforce_load_status_transition();

CREATE TRIGGER trg_loads_set_updated_at
BEFORE UPDATE ON loads
FOR EACH ROW
EXECUTE FUNCTION set_updated_at();
